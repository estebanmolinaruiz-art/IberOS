#!/usr/bin/env python3
"""OVERLAY-50: actual pixel overlays for all 188 Moleta components,
each against the best ranking among all 286 signary entries.
Geometric illustration only, no archaeological sign identification.
"""
from pathlib import Path
import cv2,numpy as np,sys,json,hashlib
from PIL import Image,ImageDraw
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import atlas48_all_signs as atlas
S=P/"segment34_results";O=P/"overlay50_results";O.mkdir(exist_ok=True)
SRC=atlas.results;REFERENCES={r["cp"]:r for r in atlas.refs}
N=96
def padded_normalize(a):
 ys,xs=np.where(a>0)
 if not len(xs):return np.zeros((N,N),np.uint8)
 box=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
 scale=min((N-18)/max(1,box.shape[0]),(N-18)/max(1,box.shape[1]))
 box=cv2.resize(box.astype(np.uint8),
       (max(1,int(round(box.shape[1]*scale))),max(1,int(round(box.shape[0]*scale)))),
       interpolation=cv2.INTER_NEAREST)
 dest=np.zeros((N,N),np.uint8);y=(N-box.shape[0])//2;x=(N-box.shape[1])//2
 dest[y:y+box.shape[0],x:x+box.shape[1]]=box
 return dest
def translate(a,dx,dy):
 M=np.array([[1,0,dx],[0,1,dy]],dtype=np.float32)
 return cv2.warpAffine(a,M,(N,N),flags=cv2.INTER_NEAREST,borderValue=0)
def overlap(a,b):
 z=np.count_nonzero(a&b)
 return z/max(1,np.count_nonzero(a|b))
def fit(a,b):
 best=(-1,None,None)
 for steps in [-2,-1,0,1,2]:
  variant=cv2.erode(b,np.ones((3,3),np.uint8),iterations=-steps) if steps<0 else (
       cv2.dilate(b,np.ones((3,3),np.uint8),iterations=steps) if steps>0 else b)
  if not variant.any():continue
  for dx in [-4,-2,0,2,4]:
   for dy in [-4,-2,0,2,4]:
    moved=translate(variant,dx,dy)
    score=overlap(a,moved)
    if score>best[0]:best=(score,moved,{"stroke_steps":steps,"shift":[dx,dy]})
 return best
sources={}
for fig in [4,5]:
 gray=cv2.imread(str(S/f"moleta_fig{fig}_candidate_zone.png"),0);assert gray is not None
 _,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 _,lab,stat,_=cv2.connectedComponentsWithStats(bin,8)
 sources[fig]=(gray,lab,stat)
out=[]
for ix,item in enumerate(SRC):
 fig=item["figure"];idx=item["component"];x0,y0,x1,y1=item["bbox"]
 gray,labels,stat=sources[fig]
 x,y,w,h,area=[int(v) for v in stat[idx]]
 if [x,y,x+w,y+h]!=item["bbox"]:raise RuntimeError("Frozen component ROI mismatch")
 a=padded_normalize((labels[y0:y1,x0:x1]==idx).astype(np.uint8))
 top=item["top_five"][0]
 b=padded_normalize(REFERENCES[top["cp"]]["mask"])
 if top["orientation"]=="mirrored":a=cv2.flip(a,1)
 base=overlap(a,b);optimized,adjusted,params=fit(a,b)
 both=((a>0)&(adjusted>0))
 overlay=np.zeros((N,N,3),np.uint8)
 overlay[(a>0)&~both]=[25,210,232]
 overlay[(adjusted>0)&~both]=[236,55,55]
 overlay[both]=[255,255,255]
 # nearest neighbor pixel graphic, no fake visible details
 panel=Image.new("RGB",(490,200),(246,247,247))
 draw=ImageDraw.Draw(panel)
 context=Image.fromarray(gray).convert("RGB")
 context_pen=ImageDraw.Draw(context)
 context_pen.rectangle((x0-4,y0-4,x1+4,y1+4),outline=(255,25,25),width=2)
 local=context.crop((max(0,x0-28),max(0,y0-28),min(gray.shape[1],x1+28),min(gray.shape[0],y1+28)))
 panel.paste(local.resize((150,150)),(8,28))
 panel.paste(Image.fromarray(overlay).resize((150,150),Image.Resampling.NEAREST),(168,28))
 panel.paste(Image.fromarray(a*255).convert("RGB").resize((150,150),Image.Resampling.NEAREST),(328,28))
 draw.text((8,7),f"{item['id']}  ->  {top['variant']}  [hypothesis]",fill=(10,10,10))
 draw.text((8,181),"Context",fill=(20,20,20))
 draw.text((171,181),f"IoU: {100*optimized:.1f}%",fill=(20,20,20))
 draw.text((330,181),"Original trace",fill=(20,20,20))
 path=O/f"overlay_{fig}_{idx:04d}.png"
 panel.save(path,optimize=True)
 out.append({"id":item["id"],"figure":fig,"component":idx,"bbox":item["bbox"],
   "top_reference":top["variant"],"signary_cp":top["cp"],"mirrored":top["orientation"]=="mirrored",
   "rank_score_pct":top["similarity_pct"],"iou_before_pct":round(base*100,2),
   "iou_adjusted_pct":round(optimized*100,2),"adjustment":params,
   "overlay_filename":path.name,"status":"UNVERIFIED_INK_FRAGMENT"})
# contact sheet top 30 by rank score, note high-score lines are often trivial and must not be interpreted
ordered=sorted(out,key=lambda r:r["rank_score_pct"],reverse=True)
contact=Image.new("RGB",(1000,((min(len(ordered),30)+1)//2)*200),(245,245,245))
for n,r in enumerate(ordered[:30]):
 thumb=Image.open(O/r["overlay_filename"])
 contact.paste(thumb,((n%2)*500,(n//2)*200))
contact.save(O/"top30_contact_sheet.png",optimize=True)
(O/"all_188_overlays.json").write_text(json.dumps(out,indent=2,ensure_ascii=False),encoding="utf-8")
report={"protocol":"OVERLAY-50","reference_type":"Original Cathalaunia 286-code font",
 "source_figures":2,"all_components":len(SRC),"generated_overlays":len(out),
 "method":"Original component-mask exact pixel crop; preserve proportions; normalize to 96x96; compare top ranked signary reference with +/-2 stroke thickness and residual +/-4 px translations; render red/cyan/white diagnostics",
 "iou_is_optimized_in_sample":True,"ranking_score_distinct_from_iou":True,
 "independently_identified_complete_signs":0,
 "findings":["Some tight vertical strokes and structural drawing lines can match simple fonts very strongly.",
 "Largest adjusted IoU is not evidence that the region is a full Iberian sign.",
 "Photographs and editorial illustrations are one physical object, not independent samples."],
 "file_coverage":"188 images + contact sheet + per-case coordinate manifest",
 "rights":"Only 24h Github Actions research artifact; no figures or source font committed",
 "top_examples":[{"id":r["id"],"variant":r["top_reference"],"iou_adjusted_pct":r["iou_adjusted_pct"],
    "rank_score_pct":r["rank_score_pct"]} for r in ordered[:10]]}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
assert report["generated_overlays"]==188 and report["independently_identified_complete_signs"]==0
print("OVERLAY50_SUMMARY",json.dumps({k:v for k,v in report.items() if k not in ("findings","top_examples")},ensure_ascii=False))
print("OVERLAY50_TOP",json.dumps(report["top_examples"],ensure_ascii=False))
