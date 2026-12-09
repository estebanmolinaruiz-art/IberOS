#!/usr/bin/env python3
"""ATLAS-48: whole IberOS signary inventory vs every reproducible available Moleta CC.
Audit coverage, exhaustive all 286 codepoints incl ambiguous; skeleton&overlay scores.
Not a blind scientific glyph classifier. Raster plates only in ephemeral 24h artifact.
"""
from pathlib import Path
import csv,io,json,hashlib,urllib.request,subprocess,sys
import cv2,numpy as np
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import distance_transform_edt
from skimage.morphology import skeletonize
P=Path(__file__).resolve().parent
S=P/"segment34_results";O=P/"atlas48_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
root=P.parents[1]
cat_path=root/"data/review/cathalaunia_signary_candidates_286_v1.csv"
folch_path=root/"data/external/ibers_folch_jimenez_2024/folch_font_to_iberos_sign.csv"
cat=list(csv.DictReader(cat_path.open(encoding="utf-8-sig",newline="")))
folch=list(csv.DictReader(folch_path.open(encoding="utf-8-sig",newline="")))
assert len(cat)==286
font_url="https://cathalaunia.org/iber.ttf"
from urllib.error import URLError
fontdata=None
for _ in range(3):
 try:
  req=urllib.request.Request(font_url,headers={"User-Agent":"IberOS academic image audit/1.0"})
  fontdata=urllib.request.urlopen(req,timeout=18).read(2_000_000)
  if fontdata[:4] in (b"\x00\x01\x00\x00",b"OTTO",b"true"):break
 except URLError as e:print("font download attempt failed",repr(e)[:100],flush=True)
  # fail closed below; font files never committed
if fontdata is None or fontdata[:4] not in (b"\x00\x01\x00\x00",b"OTTO",b"true"):
 raise RuntimeError("Real signary font unavailable; refusing fabricated templates")
font=ImageFont.truetype(io.BytesIO(fontdata),110)
N=72
def normalize(a):
 ys,xs=np.where(a>0)
 if not len(xs):return np.zeros((N,N),np.uint8)
 box=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
 scale=min((N-12)/max(1,box.shape[0]),(N-12)/max(1,box.shape[1]))
 box=cv2.resize(box.astype(np.uint8),(max(1,int(round(box.shape[1]*scale))),
   max(1,int(round(box.shape[0]*scale)))),interpolation=cv2.INTER_NEAREST)
 dest=np.zeros((N,N),np.uint8);y=(N-box.shape[0])//2;x=(N-box.shape[1])//2
 dest[y:y+box.shape[0],x:x+box.shape[1]]=box
 return dest
def glyph(cp):
 im=Image.new("L",(170,170),255);ImageDraw.Draw(im).text((22,8),chr(cp),font=font,fill=0)
 return normalize((np.array(im)<160).astype(np.uint8))
refs=[]
for c in cat:
 try:cp=int(c["unicode_decimal"])
 except:continue
 a=glyph(cp)
 if a.sum()<5:continue
 refs.append({**c,"cp":cp,"mask":a})
assert len(refs)>=240
def geometry(a):
 sk=skeletonize(a.astype(bool))
 neigh=cv2.filter2D(sk.astype("uint8"),-1,np.ones((3,3),np.uint8))-sk.astype("uint8")
 ep=int(np.count_nonzero(sk&(neigh==1)))
 jun=int(np.count_nonzero(sk&(neigh>=3)))
 return sk,ep,jun
# precompute distance transforms and 1px dilation for all graph forms
for r in refs:
 sk,e,j=geometry(r["mask"])
 r["sk"]=sk;r["ep"]=e;r["jun"]=j;r["dt"]=distance_transform_edt(~sk)
 r["dil"]=cv2.dilate(r["mask"],np.ones((3,3),np.uint8))
def features(a):
 sk,ep,jun=geometry(a)
 return {"mask":a,"sk":sk,"ep":ep,"jun":jun,
         "dt":distance_transform_edt(~sk),
         "dil":cv2.dilate(a,np.ones((3,3),np.uint8)),
         "count":max(1,np.count_nonzero(a))}
def compare(f,ref):
 sk=f["sk"]
 if not sk.any():return (0,0,0)
 d1=float(ref["dt"][sk].mean())
 d2=float(f["dt"][ref["sk"]].mean()) if ref["sk"].any() else 1e3
 stroke=float(np.exp(-12*(d1+d2)/(2*N)))
 overlap_a=np.count_nonzero(f["dil"]&ref["mask"])/max(1,np.count_nonzero(ref["mask"]))
 overlap_b=np.count_nonzero(f["mask"]&ref["dil"])/f["count"]
 cover=2*overlap_a*overlap_b/max(.000001,overlap_a+overlap_b)
 topology=float(np.exp(-.4*abs(f["ep"]-ref["ep"])-.5*abs(f["jun"]-ref["jun"])))
 score=.55*stroke+.30*cover+.15*topology
 return score,stroke,cover
def candidates(gray):
 h,w=gray.shape
 _,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 _,lab,stats,_=cv2.connectedComponentsWithStats(bin,8)
 for k,(x,y,dx,dy,n) in enumerate(stats[1:],start=1):
  if n<8 or dx<2 or dy<3 or dx>.6*w or dy>.6*h or dx*dy>.11*w*h or x<4 or y<4 or x+dx>w-4 or y+dy>h-4:continue
  crop=(lab[y:y+dy,x:x+dx]==k).astype(np.uint8)
  yield (k,[int(x),int(y),int(x+dx),int(y+dy)],normalize(crop),int(n))
# Render full scope: all 286 catalogued -> every renderable; both figure plates
results=[];source_sha={}
for fig in [4,5]:
 path=S/f"moleta_fig{fig}_candidate_zone.png"
 gray=cv2.imread(str(path),0);assert gray is not None
 source_sha[f"moleta_fig{fig}"]=hashlib.sha256(path.read_bytes()).hexdigest()
 for comp,box,mask,area in candidates(gray):
  unmirrored=features(mask)
  mirrored=features(np.fliplr(mask).copy())
  e,j=unmirrored["ep"],unmirrored["jun"]
  predictions=[]
  for ref in refs:
   v,st,cv=compare(unmirrored,ref)
   # mirrored alternative is reported but not silently considered true writing direction
   mv,_,_=compare(mirrored,ref)
   orientation="mirrored" if mv>v else "as_seen"
   predictions.append((max(v,mv),ref,orientation,st,cv))
  predictions.sort(key=lambda t:t[0],reverse=True)
  top=[];codes=set()
  for v,r,orient,st,cv in predictions:
   if r["cp"] in codes:continue
   codes.add(r["cp"])
   top.append({"cp":r["cp"],"variant":r["source_variant_label"],"editorial_value":r["value_candidate"],
       "catalog_class":r["class"],"source_status":r["activation_status"],
       "similarity_pct":round(v*100,2),"orientation":orient})
   if len(top)==5:break
  results.append({"id":f"AT48-MOL-F{fig}-C{comp:04d}","figure":fig,"component":comp,
   "bbox":box,"source_pixels":area,"endpoints":e,"junction_pixels":j,
   "top_five":top,"match_margin_pct":round(top[0]["similarity_pct"]-top[1]["similarity_pct"],2),
   "image_type":"FULL_FIGURE_COMPONENT_NOT_VERIFIED_GLYPH",
   "prediction_status":"ABSTAIN_NOT_PALAEO_VALIDATED"})
# external glyph source availability: Folch is documentary mapping, not independently complete shapes
allcat={c["unicode_decimal"] for c in cat}
used={str(r["cp"]) for r in refs}
hist={}
for x in results:
 key=x["top_five"][0]["catalog_class"]
 hist[key]=hist.get(key,0)+1
with (O/"top_five_all_components.json").open("w",encoding="utf8") as f:json.dump(results,f,ensure_ascii=False,indent=2)
with (O/"top_five_summary.csv").open("w",encoding="utf8",newline="") as f:
 w=csv.writer(f);w.writerow(["candidate","figure","component","bbox","top_variant","top_pct","runner_up","margin_pct","orientation","endpoints","junction_pixels","status"])
 for r in results:
  w.writerow([r["id"],r["figure"],r["component"],json.dumps(r["bbox"]),r["top_five"][0]["variant"],
   r["top_five"][0]["similarity_pct"],r["top_five"][1]["variant"],r["match_margin_pct"],r["top_five"][0]["orientation"],
   r["endpoints"],r["junction_pixels"],r["prediction_status"]])
report={"protocol":"ATLAS-48","catalogue_entries":len(cat),
 "renderable_reference_glyphs":len(refs),"unrendered_codepoints":sorted(allcat-used,key=int),
 "signary_reference_sha256":hashlib.sha256(fontdata).hexdigest(),
 "project_folch_sign_mappings":len(folch),"source_figures":source_sha,
 "archaeological_image_sources_processed":2,
 "components_compared":len(results),"template_comparisons":len(results)*len(refs)*2,
 "top_class_distribution":hist,"independent_verified_signs":0,
 "unprocessed_or_unqualified_sources":[
 {"source":"user ibers_febrer_24.xls","status":"LEGACY_BIFF_AND_CUSTOM_FONTS_NOT_VISUALLY_RENDERED","reason":"Spreadsheet is a corpus of inscriptions, not verified per-glyph raster shapes; do not pretend its characters are real sign silhouettes"},
 {"source":"Orleyl Fletcher 1981 original PDF","status":"PRIMARY_PDF_NOT_AVAILABLE_IN_THIS_RUN","reason":"Past panels/110 crops documented but not mounted as image bytes; cannot regenerate without independently locating primary file"},
 {"source":"Serreta I 1992 primary PDF","status":"PRIMARY_PDF_NOT_AVAILABLE_IN_THIS_RUN","reason":"Prior report documents images, file bytes unavailable in this run"},
 {"source":"Wikimedia IberOS-Write 26 SVG glyphs","status":"SOURCE_FETCH_NOT_EXECUTED_IN_THIS_RUN","reason":"Separate real SVG signary family with individual license verification required"},
 {"source":"site webp covers/3D models","status":"EXCLUDED_NON_EPIGRAPHIC","reason":"Presentation covers and symbolic renders are not authoritative ink/engraving glyph ROIs"}],
 "signary_score_is_probability":False,
 "quality_limits":["Neither image offers certified sign-level ROIs or an independent reader.","One physical object cannot be treated as independent training vs test.",
 "Raw connected-component matches reward line fragments and typographic strokes.","Mirrored hypotheses are tracked separately and must not be interpreted as genuine writing orientation.","Optimizing visual fit over many variants can create accidental resemblance."],
 "status":"REPRODUCIBLE_IMAGE_GEOMETRY_EXPLORATORY_NOT_VALIDATED"}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
assert report["independent_verified_signs"]==0 and len(results)>0
print("ATLAS48_SUMMARY",json.dumps({k:v for k,v in report.items() if k not in ("quality_limits","unprocessed_or_unqualified_sources")},ensure_ascii=False))
print("TOP_SAMPLE",json.dumps(results[:3],ensure_ascii=False))
