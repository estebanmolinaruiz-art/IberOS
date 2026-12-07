"""SIM41: Monte Carlo perturbation of real Moleta source graphics; NO glyph labels."""
from pathlib import Path
import cv2,numpy as np,sys,subprocess,csv,json,hashlib
P=Path(__file__).resolve().parent
S=P/"segment34_results";O=P/"sim41_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
seed=410526;rng=np.random.default_rng(seed)
conditions={"contrast_minus20":(.8,2,0,0),"contrast_plus20":(1.2,2,0,0),
 "noise8":(1,8,0,0),"erase1pct":(1,4,.01,0),"erase3pct":(1,4,.03,0),
 "rotate_plus1":(1,2,0,1),"rotate_minus1":(1,2,0,-1)}
def detect(img):
 h,w=img.shape;_,a=cv2.threshold(img,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 _,_,st,_=cv2.connectedComponentsWithStats(a,8)
 return [(int(x),int(y),int(x+dx),int(y+dy)) for x,y,dx,dy,n in st[1:]
   if n>=8 and dx>=2 and dy>=3 and dx<.6*w and dy<.6*h and dx*dy<.11*w*h
   and x>=4 and y>=4 and x+dx<w-4 and y+dy<h-4]
def transform(img,c):
 alpha,noise,loss,angle=c;h,w=img.shape
 a=np.uint8(np.clip((img.astype(float)-127.5)*alpha+127.5+rng.normal(0,noise,img.shape),0,255))
 for _ in range(round(loss*h*w/9)):
  x=int(rng.integers(0,w-3));y=int(rng.integers(0,h-3));a[y:y+3,x:x+3]=255
 if angle:a=cv2.warpAffine(a,cv2.getRotationMatrix2D((w/2,h/2),angle,1),(w,h),borderValue=255)
 return a
def intersection_over_union(a,b):
 z=max(0,min(a[2],b[2])-max(a[0],b[0]))*max(0,min(a[3],b[3])-max(a[1],b[1]))
 total=(a[2]-a[0])*(a[3]-a[1])+(b[2]-b[0])*(b[3]-b[1])-z
 return z/total if total else 0
def match(a,b):
 edges=sorted([(intersection_over_union(x,y),i,j) for i,x in enumerate(a) for j,y in enumerate(b)],reverse=True)
 aa=set();bb=set();out=0
 for v,i,j in edges:
  if v<.5:break
  if i not in aa and j not in bb:aa.add(i);bb.add(j);out+=1
 return out
def null_shuffle(b,h,w):
 out=[]
 for x,y,x2,y2 in b:
  dx=x2-x;dy=y2-y
  if dx>=w-8 or dy>=h-8:continue
  xx=int(rng.integers(4,w-dx-3));yy=int(rng.integers(4,h-dy-3))
  out.append((xx,yy,xx+dx,yy+dy))
 return out
def main():
 rows=[];sources=[]
 for fig in [4,5]:
  path=S/f"moleta_fig{fig}_candidate_zone.png";img=cv2.imread(str(path),0)
  if img is None:raise RuntimeError("Missing original Moleta figure; synthetic fallback forbidden")
  h,w=img.shape;ref=detect(img)
  sources.append({"figure":fig,"n_original":len(ref),"image_sha256":hashlib.sha256(path.read_bytes()).hexdigest()})
  for name,c in conditions.items():
   for rep in range(12):
    candidate=detect(transform(img,c))
    matched=match(ref,candidate);randommatched=match(ref,null_shuffle(candidate,h,w))
    rows.append({"figure":fig,"condition":name,"rep":rep,"source_count":len(ref),
      "candidate_count":len(candidate),"matched":matched,"null_matched":randommatched,
      "retention":matched/max(1,len(ref)),"null_retention":randommatched/max(1,len(ref))})
 with (O/"trials.csv").open("w",newline="",encoding="utf-8") as f:
  wr=csv.DictWriter(f,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
 summary=[]
 for fig in [4,5]:
  for name in conditions:
   rr=[x for x in rows if x["figure"]==fig and x["condition"]==name]
   a=np.array([x["retention"] for x in rr]);n=np.array([x["null_retention"] for x in rr])
   summary.append({"figure":fig,"condition":name,"reps":len(rr),
     "mean_retention":round(float(a.mean()),4),"min_retention":round(float(a.min()),4),
     "max_retention":round(float(a.max()),4),"mean_random_location":round(float(n.mean()),4),
     "mean_difference":round(float((a-n).mean()),4),"trials_above_null":int((a>n).sum())})
 report={"protocol":"SIM41","seed":seed,"repeats_per_condition":12,"trials":len(rows),
   "source_image_sha256":sources,"summary":summary,"reference":"Otsu connected components on original figure",
   "measurement":"one-to-one IoU 0.5 of bounding boxes","null":"shuffled locations, fixed box sizes",
   "independent_signs_confirmed":0,"generalization_score":None,"translation_claims":0,
   "warnings":["Pixel-level repeatability is not sign identification.","All repeats are on one artifact, not independent samples.",
               "Shuffled null is geometric not paleographic.","No editorial labels used."]}
 (O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
 assert len(rows)==168 and report["independent_signs_confirmed"]==0
 print("SIM41",json.dumps({"source":sources,"summary":summary,"trials":len(rows)},ensure_ascii=False))
