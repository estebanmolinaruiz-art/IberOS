#!/usr/bin/env python3
"""MATCH-45: dimensionless stroke-point matching with skeleton overlays.
Hypotheses only. No sign is paleographically validated by this code.
"""
from pathlib import Path
import cv2,numpy as np,json,csv,subprocess,sys,hashlib,io,urllib.request
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import distance_transform_edt
from skimage.morphology import skeletonize
P=Path(__file__).resolve().parent
S=P/"segment34_results";O=P/"match45_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
with Path("data/review/cathalaunia_signary_candidates_286_v1.csv").open(newline="",encoding="utf-8-sig") as f: catalog=list(csv.DictReader(f))
fontdata=None
for attempt in range(3):
 try:
  request=urllib.request.Request("https://cathalaunia.org/iber.ttf",headers={"User-Agent":"IberOS academic image audit/1.0"})
  fontdata=urllib.request.urlopen(request,timeout=12).read(2_000_000)
  if fontdata[:4] in (b"\x00\x01\x00\x00",b"OTTO",b"true"):break
  fontdata=None
 except Exception as exc:
  print("REFERENCE_RETRIEVAL_ATTEMPT_FAILED",attempt+1,repr(exc),flush=True)
  fontdata=None
font=ImageFont.truetype(io.BytesIO(fontdata),110) if fontdata is not None else None
if font is None:print("SOURCE_SIGNARY_UNAVAILABLE: geometric point atlas only; no fabricated comparison",flush=True)
SIZE=64
def norm(im):
 ys,xs=np.where(im!=0)
 if not len(xs):return np.zeros((SIZE,SIZE),np.uint8)
 box=im[ys.min():ys.max()+1,xs.min():xs.max()+1]
 scale=min((SIZE-10)/box.shape[1],(SIZE-10)/box.shape[0])
 target=(max(1,int(round(box.shape[1]*scale))),max(1,int(round(box.shape[0]*scale))))
 small=cv2.resize(box.astype(np.uint8),target,interpolation=cv2.INTER_NEAREST)
 out=np.zeros((SIZE,SIZE),np.uint8)
 x=(SIZE-target[0])//2;y=(SIZE-target[1])//2
 out[y:y+target[1],x:x+target[0]]=small
 return out
def render(cp):
 im=Image.new("L",(170,170),255)
 ImageDraw.Draw(im).text((22,8),chr(cp),font=font,fill=0)
 return norm(np.array(im)<160)
_graph_cache={}
def point_graph(mask):
 key=mask.tobytes()
 if key in _graph_cache:return _graph_cache[key]
 sk=skeletonize(mask.astype(bool)).astype(np.uint8)
 # 8-neighbour count; count endpoints and junctions in clusters
 sums=cv2.filter2D(sk,-1,np.ones((3,3),np.uint8),borderType=cv2.BORDER_CONSTANT)-sk
 ys,xs=np.where((sk>0)&(sums==1))
 ey,ex=np.where((sk>0)&(sums>=3))
 def clusters(yy,xx):
  m=np.zeros(sk.shape,np.uint8);m[yy,xx]=255
  n,labels,st,cen=cv2.connectedComponentsWithStats(m,8)
  return [tuple(map(float,cen[i])) for i in range(1,n) if st[i,cv2.CC_STAT_AREA]>=1]
 ends=clusters(ys,xs);junctions=clusters(ey,ex)
 # 2D turning points on the skeleton are unstable: use a conservative
 # discrete curvature proxy for edges away from junctions.
 curvature=[]
 for y,x in zip(*np.where((sk>0)&(sums==2))):
  if x<3 or y<3 or x>SIZE-4 or y>SIZE-4:continue
  if len(curvature)>250:break
  window=sk[y-2:y+3,x-2:x+3]
  if int(window.sum())>=5:
   yy,xx=np.where(window)
   xy=np.column_stack([xx-2,yy-2])
   eig=np.linalg.eigvalsh(np.cov(xy,rowvar=False)) if len(xy)>2 else np.array([0,1])
   if eig[-1]>0 and eig[0]/eig[-1]>.075:
    curvature.append((float(x),float(y)))
 result=(sk,ends,junctions,curvature)
 _graph_cache[key]=result
 return result
_dt_cache={}
def get_dt(mask):
 key=mask.tobytes()
 if key not in _dt_cache:_dt_cache[key]=distance_transform_edt(1-(mask>0).astype(np.uint8))
 return _dt_cache[key]
def metric(a,b):
 # Size-normalized, translation-normalized, reflection as an explicit variant.
 sk1,e1,j1,c1=point_graph(a);sk2,e2,j2,c2=point_graph(b)
 if not sk1.any() or not sk2.any():return 0,{}
 d2=get_dt(sk2);d1=get_dt(sk1)
 dist=(float(d2[sk1>0].mean())+float(d1[sk2>0].mean()))/2/SIZE
 skeleton_score=float(np.exp(-14*dist))
 count=lambda x,y:float(np.exp(-.65*abs(len(x)-len(y))))
 endpoint_score=count(e1,e2);junction_score=count(j1,j2)
 total=.74*skeleton_score+.15*endpoint_score+.11*junction_score
 return total,{"skeleton":round(skeleton_score,4),"endpoints":(len(e1),len(e2)),
  "junctions":(len(j1),len(j2)),"chamfer_scaled":round(dist,5)}
refs=[]
for row in catalog:
 if font is None:continue
 if row["class"] in ("OTHER_OR_SPECIAL","NEEDS_MANUAL_REVIEW"):continue
 try:cp=int(row["unicode_decimal"])
 except:continue
 image=render(cp)
 if image.sum()>8:refs.append((cp,row["source_variant_label"],image))
if font is not None:assert len(refs)>100
def component_rois(gray):
 h,w=gray.shape
 _,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 n,lab,stat,_=cv2.connectedComponentsWithStats(bin,8)
 for k,(x,y,dx,dy,area) in enumerate(stat[1:],start=1):
  if area<8 or dx<2 or dy<3 or dx>.6*w or dy>.6*h or dx*dy>.11*w*h or x<4 or y<4 or x+dx>w-4 or y+dy>h-4:continue
  cropped=(lab[y:y+dy,x:x+dx]==k).astype(np.uint8)
  yield k,(int(x),int(y),int(x+dx),int(y+dy)),cropped
rows=[];review=[]
for fig in (4,5):
 path=S/f"moleta_fig{fig}_candidate_zone.png"
 gray=cv2.imread(str(path),0)
 overlay=Image.open(path).convert("RGB");pen=ImageDraw.Draw(overlay)
 cand=list(component_rois(gray))
 for k,box,img in cand:
  normalized=norm(img)
  sk,ends,junct,curv=point_graph(normalized)
  # Point coordinates are in normalized 64x64 and do not infer real order of pen movement.
  # Optional flip is explicitly flagged, not merged into unmirrored score.
  rankings=[]
  for cp,label,mask in refs:
   s,d=metric(normalized,mask)
   m,dm=metric(np.fliplr(normalized).copy(),mask)
   rankings.append((s,cp,label,"as_seen",d))
   rankings.append((m,cp,label,"mirrored",dm))
  rankings.sort(key=lambda t:t[0],reverse=True)
  # Prevent mirrored same reference from being counted as 'runner up' for margin;
  # report both rankings but compare unique codepoints.
  distinct=[];used=set()
  for value,cp,label,orientation,det in rankings:
   if cp in used:continue
   used.add(cp)
   distinct.append((value,cp,label,orientation,det))
   if len(distinct)==5:break
  top=distinct[0][0] if distinct else 0.0
  margin=(top-distinct[1][0]) if len(distinct)>1 else 0.0
  item={"id":f"MOL45-F{fig}-C{k:04d}","figure":fig,"component":k,"bbox":box,
   "skeleton_point_count":int(sk.sum()),"endpoints":len(ends),"junctions":len(junct),
   "turning_point_candidates":len(curv),"normalized_points":{"endpoints":ends,"junctions":junct,
      "turning_points":curv[:60]},
   "top_five":[{"rank":i+1,"codepoint":int(cp),"variant":label,"orientation":ori,
      "geometry_similarity_pct":round(v*100,2),"details":det}
      for i,(v,cp,label,ori,det) in enumerate(distinct)],
   "best_similarity_pct":round(top*100,2),"second_margin_pct":round(margin*100,2),
   "mirroring_only_hypothesis":distinct[0][3]=="mirrored",
   "priority_only":bool(top>=.90 and margin>=.08),
   "final_status":"ABSTAIN_NOT_WHOLE_GLYPH_VERIFIED","reading_probability":None}
  rows.append(item)
  if item["priority_only"]:review.append(item)
  # Original-image skeleton traced as lines at actual pixel coordinates and
  # marks actual endpoints and junctions of the connected component.
  local_sk=skeletonize(img.astype(bool))
  ys,xs=np.where(local_sk)
  x0,y0,x1,y1=box
  for x,y in zip(xs[::max(1,len(xs)//200)],ys[::max(1,len(ys)//200)]):
   overlay.putpixel((x0+int(x),y0+int(y)),(0,200,215))
  for x,y in ends:
   px=x0+(x+0.5)*(x1-x0)/SIZE;py=y0+(y+0.5)*(y1-y0)/SIZE
   pen.ellipse((px-2,py-2,px+2,py+2),fill=(255,200,0))
  for x,y in junct:
   px=x0+(x+0.5)*(x1-x0)/SIZE;py=y0+(y+0.5)*(y1-y0)/SIZE
   pen.rectangle((px-2,py-2,px+2,py+2),fill=(240,15,40))
 overlay.save(O/f"moleta_fig{fig}_skeleton_points_research_only.png")
with (O/"point_rankings.json").open("w",encoding="utf8") as f:json.dump(rows,f,ensure_ascii=False,indent=2)
report={"protocol":"MATCH-45","source":"Moleta original photographs and drawings via SEGMENT-34",
 "reference_font_sha256":hashlib.sha256(fontdata).hexdigest() if fontdata is not None else None,
 "reference_status":"AVAILABLE" if fontdata is not None else "DOWNLOAD_FAILED_NO_RANKINGS",
 "reference_forms":len(refs),"total_image_components":len(rows),
 "method":"scale-normalized 64x64 skeletons, symmetric distance transform, endpoints and junction counts",
 "weights":{"skeleton_distance":.74,"endpoints":.15,"junctions":.11},
 "orientation":"as_seen or horizontal reflection; reflection is a separate hypothesis and not evidence for actual writing orientation",
 "reference_score_probability":False,"threshold_priority_only":{"similarity":90,"unique_variant_margin":8},
 "priority_count":len(review),"priority_examples":[{"id":r["id"],"match":r["top_five"][0],
       "margin_pct":r["second_margin_pct"]} for r in sorted(review,key=lambda x:x["best_similarity_pct"],reverse=True)[:15]],
 "independent_complete_glyphs":0,"accepted_readings":0,
 "warnings":["Point skeletons and endpoints depend on rasterisation and artefact noise.",
 "No chronological pen movement inferred from 2D image.",
 "Geometric score is not calibrated to correctness.",
 "No photo/drawing independent pixel-to-glyph validation; figures may contain noise.",
 "Size explicitly removed but shape asymmetry and local affine distortion remain.",
 "Do not redistribute the source font or publisher images."]}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
assert report["accepted_readings"]==0
print("MATCH45",json.dumps({k:v for k,v in report.items() if k not in ("warnings",)},ensure_ascii=False))
