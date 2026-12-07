#!/usr/bin/env python3
"""ATLAS-49: 26 IberOS-Write Wikimedia SVGs vs all two-figure Moleta CC candidates.
Wikimedia designs are non-archaeological schematics. Missing assets are recorded.
No source images redistributed, permissions recorded from Commons API.
"""
from pathlib import Path
import cv2,numpy as np,sys,json,io,hashlib,time
import cairosvg
from PIL import Image
from skimage.morphology import skeletonize
from scipy.ndimage import distance_transform_edt
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from bridge import from_write_page
from fetch_write_svgs import fetch_one
S=P/"segment34_results";O=P/"atlas49_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 import subprocess
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
root=P.parents[1];names=from_write_page(root/"site/write/index.html")
assert len(names)==26
N=72
def normalize(a):
 yy,xx=np.where(a>0)
 if not len(xx):return np.zeros((N,N),np.uint8)
 box=a[yy.min():yy.max()+1,xx.min():xx.max()+1]
 sc=min((N-12)/max(1,box.shape[0]),(N-12)/max(1,box.shape[1]))
 box=cv2.resize(box.astype(np.uint8),(max(1,round(box.shape[1]*sc)),max(1,round(box.shape[0]*sc))),interpolation=cv2.INTER_NEAREST)
 out=np.zeros((N,N),np.uint8);y=(N-box.shape[0])//2;x=(N-box.shape[1])//2
 out[y:y+box.shape[0],x:x+box.shape[1]]=box
 return out
def feature(a):
 sk=skeletonize(a.astype(bool))
 neigh=cv2.filter2D(sk.astype("uint8"),-1,np.ones((3,3),np.uint8))-sk.astype("uint8")
 return {"mask":a,"sk":sk,"distance":distance_transform_edt(~sk),
 "ep":int(np.count_nonzero(sk&(neigh==1))),"jn":int(np.count_nonzero(sk&(neigh>=3))),
 "dilation":cv2.dilate(a,np.ones((3,3),np.uint8)),"count":max(1,np.count_nonzero(a))}
def sim(a,b):
 if not a["sk"].any() or not b["sk"].any():return 0.
 d=(float(a["distance"][b["sk"]].mean())+float(b["distance"][a["sk"]].mean()))/2/N
 stroke=float(np.exp(-12*d))
 x=np.count_nonzero(a["dilation"]&b["mask"])/b["count"]
 y=np.count_nonzero(b["dilation"]&a["mask"])/a["count"]
 overlap=2*x*y/max(.000001,x+y)
 topology=float(np.exp(-.4*abs(a["ep"]-b["ep"])-.5*abs(a["jn"]-b["jn"])))
 return .55*stroke+.30*overlap+.15*topology
refs=[];source_attempts=[]
for i,(value,name) in enumerate(names.items()):
 try:
  # Source metadata and exact Wikimedia SVG bytes, never invent a fallback glyph
  body,url,rights=fetch_one(name)
  assert len(body)<1_000_000
  png=cairosvg.svg2png(bytestring=body,output_width=220,output_height=220)
  rgba=np.array(Image.open(io.BytesIO(png)).convert("RGBA"))
  alpha=rgba[:,:,3]
  # Alpha is foreground for transparent diagrams; for opaque backgrounds use darkness.
  dark=np.min(rgba[:,:,:3],axis=2)<145
  transparent=np.count_nonzero(alpha==0)>.01*alpha.size
  mask=((alpha>30) if transparent else dark).astype(np.uint8)
  a=normalize(mask)
  if a.sum()<10:raise RuntimeError("no graphic silhouette extracted")
  refs.append({"value":value,"name":name,"url":url,"sha256":hashlib.sha256(body).hexdigest(),
      "rights_metadata":rights,"shape":feature(a)})
  source_attempts.append({"value":value,"status":"SVG_RENDERED","sha256":hashlib.sha256(body).hexdigest(),
       "url":url,"rights_metadata":rights})
 except Exception as e:
  source_attempts.append({"value":value,"status":"SOURCE_UNAVAILABLE","error":str(e)[:160]})
 print("AT49_FETCH",value,source_attempts[-1]["status"],flush=True)
 time.sleep(0.65)
rows=[]
if refs:
 for fig in [4,5]:
  gray=cv2.imread(str(S/f"moleta_fig{fig}_candidate_zone.png"),0);h,w=gray.shape
  _,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
  _,lab,st,_=cv2.connectedComponentsWithStats(bin,8)
  for k,(x,y,dx,dy,n) in enumerate(st[1:],start=1):
   if n<8 or dx<2 or dy<3 or dx>.6*w or dy>.6*h or dx*dy>.11*w*h or x<4 or y<4 or x+dx>w-4 or y+dy>h-4:continue
   crop=(lab[y:y+dy,x:x+dx]==k).astype(np.uint8)
   a=feature(normalize(crop));mir=feature(np.fliplr(a["mask"]).copy())
   matches=[]
   for r in refs:
    v=sim(a,r["shape"]);mv=sim(mir,r["shape"])
    matches.append({"value":r["value"],"score_pct":round(100*max(v,mv),2),
          "orientation":"mirrored" if mv>v else "as_seen",
          "source_svg":r["name"]})
   matches.sort(key=lambda t:t["score_pct"],reverse=True)
   rows.append({"id":f"AT49-MOL-F{fig}-C{k:04d}","bbox":[int(x),int(y),int(x+dx),int(y+dy)],
       "best_five":matches[:5],"status":"ABSTAIN_NOT_VERIFIED"})
(O/"top_five_svg.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2),encoding="utf-8")
(O/"source_manifest.json").write_text(json.dumps(source_attempts,ensure_ascii=False,indent=2),encoding="utf-8")
report={"protocol":"ATLAS-49","expected_iberos_write_svg_sources":26,
 "downloaded_rendered":len(refs),"failed":26-len(refs),"geometric_candidates":len(rows),
 "comparisons_including_reflections":len(rows)*len(refs)*2,
 "source_type":"Wikimedia schematic signs, not archeological glyph images",
 "use_as_independent_photographic_gold":False,
 "has_verified_glyph_photograph_matches":False,
 "predictions_validated":0,
 "rights":"Per-asset provenance and license metadata in source_manifest; do not redistribute downloaded source SVG automatically",
 "limitations":["SVG glyphs are schematic and may differ from epigraphic allographs.",
 "Not calibrated against independent glyph truth labels.",
 "Source availability or license restrictions cause explicit omissions, never synthetic replacements."]}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
print("ATLAS49_SUMMARY",json.dumps({k:v for k,v in report.items() if k!="limitations"},ensure_ascii=False))
