#!/usr/bin/env python3
"""OVERLAY-47 | six actual Moleta connected components vs Cathalaunia ba1 source glyph.
Produce contextual scientific overlays, optimize *display* scale, stroke and translation.
High geometric fit is not a glyph identification. All images ephemeral (CC BY-NC-ND).
"""
from pathlib import Path
import cv2,numpy as np,sys,json,urllib.request,io,time,hashlib
from PIL import Image,ImageFont,ImageDraw
P=Path(__file__).resolve().parent
S=P/"segment34_results";O=P/"overlay47_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 import subprocess
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
TARGETS=[{"component":67,"bbox":[104,303,106,323],"orientation":"as_seen"},
 {"component":81,"bbox":[504,391,506,417],"orientation":"mirrored"},
 {"component":123,"bbox":[104,550,106,591],"orientation":"as_seen"},
 {"component":124,"bbox":[253,551,255,591],"orientation":"as_seen"},
 {"component":125,"bbox":[340,551,342,592],"orientation":"as_seen"},
 {"component":126,"bbox":[504,554,506,591],"orientation":"as_seen"}]
reference_url="https://cathalaunia.org/iber.ttf"
fontdata=None
for attempt in range(4):
 try:
  request=urllib.request.Request(reference_url,headers={"User-Agent":"IberOS academic image audit/1.0"})
  fontdata=urllib.request.urlopen(request,timeout=15).read(2_000_000)
  if fontdata[:4] in (b"\x00\x01\x00\x00",b"OTTO",b"true"):break
  fontdata=None
 except Exception as exc:
  print("FONT_RETRIEVAL_FAILED",attempt+1,str(exc)[:130],flush=True)
  time.sleep(2)
if fontdata is None:raise RuntimeError("Cannot reproduce source ba1 font; abstaining instead of faking an overlay")
font=ImageFont.truetype(io.BytesIO(fontdata),size=210)
im=Image.new("L",(300,300),255)
ImageDraw.Draw(im).text((35,12),chr(83),font=font,fill=0)
fontmask=(np.array(im)<160).astype(np.uint8)
assert fontmask.sum()>15,"No ba1 glyph rendered from reference font"
def normalize(a,N=128):
 y,x=np.where(a>0)
 if not len(x):return np.zeros((N,N),np.uint8)
 r=a[y.min():y.max()+1,x.min():x.max()+1]
 scale=min((N-24)/max(1,r.shape[0]),(N-24)/max(1,r.shape[1]))
 new=cv2.resize(r,(max(1,round(r.shape[1]*scale)),max(1,round(r.shape[0]*scale))),interpolation=cv2.INTER_NEAREST)
 dest=np.zeros((N,N),np.uint8)
 yy=(N-new.shape[0])//2;xx=(N-new.shape[1])//2
 dest[yy:yy+new.shape[0],xx:xx+new.shape[1]]=new
 return dest
def iou(a,b):
 z=np.count_nonzero((a>0)&(b>0))
 return z/max(1,np.count_nonzero((a>0)|(b>0)))
def shift(a,dx,dy):
 M=np.array([[1,0,dx],[0,1,dy]],dtype=np.float32)
 return cv2.warpAffine(a,M,(a.shape[1],a.shape[0]),flags=cv2.INTER_NEAREST,borderValue=0)
def align(a,b):
 # Geometric fit: match reference width *only after* independent scale normalization,
 # modest stroke dilation/erosion and residual centering.
 best=(-1,None,None)
 for thickness in [-2,-1,0,1,2,3]:
  if thickness>0:bw=cv2.dilate(b,np.ones((3,3),np.uint8),iterations=thickness)
  elif thickness<0:bw=cv2.erode(b,np.ones((3,3),np.uint8),iterations=-thickness)
  else:bw=b
  if not np.any(bw):continue
  for dx in range(-6,7,2):
   for dy in range(-6,7,2):
    moved=shift(bw,dx,dy);score=iou(a,moved)
    if score>best[0]:best=(score,moved,{"thickness_steps":thickness,"dx":dx,"dy":dy})
 return best
gray=cv2.imread(str(S/"moleta_fig5_candidate_zone.png"),0)
if gray is None:raise RuntimeError("No original Moleta figure 5")
_,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
_,labels,stats,_=cv2.connectedComponentsWithStats(bin,8)
out=[]
for target in TARGETS:
 k=target["component"];x0,y0,x1,y1=target["bbox"]
 row=stats[k]
 expected=[int(row[0]),int(row[1]),int(row[0]+row[2]),int(row[1]+row[3])]
 if expected!=target["bbox"]:
  raise AssertionError(f"Component {k} bbox differs from frozen PREDICT-46: {expected} != {target['bbox']}")
 cut=(labels[y0:y1,x0:x1]==k).astype(np.uint8)
 a=normalize(cut);b=normalize(fontmask)
 if target["orientation"]=="mirrored":a=cv2.flip(a,1)
 base_iou=iou(a,b);best_iou,aligned,params=align(a,b)
 # Construct photo/drawing context panel with true bbox, not a crop alone.
 context=Image.fromarray(cv2.cvtColor(gray,cv2.COLOR_GRAY2RGB))
 pen=ImageDraw.Draw(context)
 pen.rectangle((x0-5,y0-5,x1+5,y1+5),outline=(255,48,48),width=3)
 pad=34;local=context.crop((max(0,x0-pad),max(0,y0-pad),min(gray.shape[1],x1+pad),min(gray.shape[0],y1+pad)))
 # Keep panels legible on a phone.
 loc=local.resize((320,320))
 red=np.zeros((128,128,3),dtype=np.uint8)
 red[...,0]=np.where(aligned>0,255,0)
 red[...,1]=np.where((a>0)&(aligned>0),255,np.where(a>0,212,0))
 red[...,2]=np.where(a>0,255,0)
 # overlap white: R+G+B
 red[(a>0)&(aligned>0)]=[255,255,255]
 overlay=Image.fromarray(red).resize((320,320),Image.Resampling.NEAREST)
 canvas=Image.new("RGB",(680,418),(248,248,248))
 canvas.paste(loc,(16,56));canvas.paste(overlay,(348,56))
 draw=ImageDraw.Draw(canvas)
 draw.text((16,12),f"MOL45-F5-C{k:04d}  |  Moleta fig. 5",fill=(20,20,20))
 draw.text((16,34),"Original + contexto",fill=(30,30,30))
 draw.text((348,34),"Cian: trazo  Rojo: referencia  Blanco: coincidencia",fill=(30,30,30))
 draw.text((16,393),f"IoU original: {100*base_iou:.1f}%  |  ajustada: {100*best_iou:.1f}%",fill=(20,20,20))
 fname=f"overlay_f5_comp{k:04d}.png"
 canvas.save(O/fname)
 out.append({"id":f"MOL45-F5-C{k:04d}","actual_component_index":k,
  "frozen_bbox":[x0,y0,x1,y1],"font_variant":"ba1","codepoint":83,
  "orientation":target["orientation"],
  "raw_normalized_iou_pct":round(100*base_iou,2),
  "optimized_iou_pct":round(100*best_iou,2),
  "alignment":params,"image":fname,
  "status":"VISUAL_COMPARISON_ONLY_NOT_A_VERIFIED_SIGN"})
report={"protocol":"OVERLAY-47","source_figure5_sha256":hashlib.sha256((S/"moleta_fig5_candidate_zone.png").read_bytes()).hexdigest(),
 "reference_font_sha256":hashlib.sha256(fontdata).hexdigest(),
 "candidates":len(out),"overlays":out,
 "method":"Fixed source component indices from PREDICT-46; exact CC pixels; normalize both mask bounding extents to 128 preserving aspect; independent dimensionless IoU; morph reference +/-2 erosion or +3 dilation, shift <=6px; choose best overlay; exclude reflection unless source match45 flagged mirrored.",
 "honest_status":"Six single-stroke candidates with 2 endpoints and 0 junctions are NONDIAGNOSTIC despite potentially high overlap.",
 "blind_accuracy":None,"independent_verified_signs":0,
 "warnings":["Font and original are fetched transiently in public GitHub Actions runner. Do not redistribute reproduced figures or source font outside temporary research artifact.",
  "An optimized fit can be high by construction; no independent phonetic probability can be inferred.",
  "Do not interpret the stroke-point order as known pen-movement chronology.",
  "This is visual comparison, not scientific label certification."]}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
assert len(out)==6 and report["independent_verified_signs"]==0
print("OVERLAY47",json.dumps({"n":len(out),"results":[{"id":r["id"],"raw":r["raw_normalized_iou_pct"],"optimized":r["optimized_iou_pct"],"adjustment":r["alignment"]} for r in out]},ensure_ascii=False))
