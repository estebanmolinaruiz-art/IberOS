#!/usr/bin/env python3
"""MATCH-44: test constrained assembly of neighbouring components before 286-signary match.
Top scores are geometric ranks, not calibrated sign readings.
"""
from pathlib import Path
import cv2,numpy as np,csv,json,urllib.request,hashlib,subprocess,sys
from PIL import Image,ImageFont,ImageDraw
P=Path(__file__).resolve().parent
S=P/"segment34_results";O=P/"match44_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
with Path("data/review/cathalaunia_signary_candidates_286_v1.csv").open(newline="",encoding="utf-8-sig") as f:catalog=list(csv.DictReader(f))
font_bytes=urllib.request.urlopen("https://cathalaunia.org/iber.ttf",timeout=30).read(2_000_000)
if len(font_bytes)<1000 or font_bytes[:4] not in (b"\x00\x01\x00\x00",b"OTTO",b"true"):
 raise RuntimeError("Reference font not independently available")
# use in-memory font only, no font file on disk
import io
ft=ImageFont.truetype(io.BytesIO(font_bytes),110)
def norm(a,size=48):
 loc=cv2.findNonZero((a>0).astype("uint8"))
 if loc is None:return np.zeros((size,size),dtype="uint8")
 x,y,w,h=cv2.boundingRect(loc);v=a[y:y+h,x:x+w]
 z=min((size-8)/max(1,w),(size-8)/max(1,h))
 v=cv2.resize(v,(max(1,round(w*z)),max(1,round(h*z))),interpolation=cv2.INTER_NEAREST)
 out=np.zeros((size,size),np.uint8);ox=(size-v.shape[1])//2;oy=(size-v.shape[0])//2
 out[oy:oy+v.shape[0],ox:ox+v.shape[1]]=v
 return out
def render(cp):
 im=Image.new("L",(170,170),255);ImageDraw.Draw(im).text((22,8),chr(cp),font=ft,fill=0)
 return norm((np.array(im)<160).astype("uint8"))
refs=[]
for row in catalog:
 if row["class"] in ("OTHER_OR_SPECIAL","NEEDS_MANUAL_REVIEW"):continue
 try:cp=int(row["unicode_decimal"])
 except ValueError:continue
 a=render(cp)
 if a.sum()>=8:refs.append((cp,row["source_variant_label"],a))
assert len(refs)>100
kernel=np.ones((3,3),np.uint8)
def sim(a,b):
 x=cv2.dilate(a,kernel);y=cv2.dilate(b,kernel)
 coverage1=(x&b).sum()/max(1,b.sum());coverage2=(y&a).sum()/max(1,a.sum())
 coverage=2*coverage1*coverage2/max(1e-10,coverage1+coverage2)
 ratio=min(a.sum(),b.sum())/max(1,a.sum(),b.sum())
 return float(.82*coverage+.18*ratio)
def match(a):
 ranked=sorted([(sim(a,v),cp,label) for cp,label,v in refs],reverse=True)
 return ranked[:5]
def components(gray):
 h,w=gray.shape
 _,bin=cv2.threshold(gray,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 _,lab,stats,_=cv2.connectedComponentsWithStats(bin,8)
 arr=[]
 for idx,(x,y,dx,dy,n) in enumerate(stats[1:],start=1):
  if n<8 or dx<2 or dy<3 or dx>.6*w or dy>.6*h or dx*dy>.11*w*h or x<4 or y<4 or x+dx>w-4 or y+dy>h-4:continue
  # Preserve only actual pixels of each connected component, not the rectangular background
  mask=np.zeros(gray.shape,np.uint8)
  mask[y:y+dy,x:x+dx]=(lab[y:y+dy,x:x+dx]==idx).astype("uint8")
  arr.append({"idx":idx,"box":(int(x),int(y),int(x+dx),int(y+dy)),"mask":mask})
 return arr
def plausible_neighbour(a,b):
 x0,y0,x1,y1=a["box"];u0,v0,u1,v1=b["box"]
 # close enough to be fragments of one sign, with vertical overlap or minimal vertical gap
 xgap=max(0,u0-x1,x0-u1);ygap=max(0,v0-y1,y0-v1)
 combined_w=max(x1,u1)-min(x0,u0);combined_h=max(y1,v1)-min(y0,v0)
 if xgap>13 or ygap>12:return False
 if combined_w>75 or combined_h>95:return False
 if combined_w<3 or combined_h<5:return False
 return True
results=[]
for fig in [4,5]:
 gray=cv2.imread(str(S/f"moleta_fig{fig}_candidate_zone.png"),0)
 cand=components(gray)
 # Only singleton and nearest neighbouring pairs, cap candidates to avoid combinatorial explosion.
 for i,a in enumerate(cand):
  near=sorted([(max(abs((a["box"][0]+a["box"][2]-b["box"][0]-b["box"][2])/2),
                         abs((a["box"][1]+a["box"][3]-b["box"][1]-b["box"][3])/2)),j)
               for j,b in enumerate(cand) if j>i and plausible_neighbour(a,b)])
  for ids in [(i,)]+[(i,j) for _,j in near[:3]]:
   composite=np.zeros_like(gray,dtype="uint8")
   for k in ids:composite |=cand[k]["mask"]
   ranking=match(norm(composite))
   top=ranking[0][0];margin=top-ranking[1][0]
   ishigh=top>=.9 and margin>=.08
   results.append({"figure":fig,"member_ids":[int(cand[k]["idx"]) for k in ids],
    "number_fragments":len(ids),"best_similarity_pct":round(top*100,2),
    "margin_pct":round(margin*100,2),
    "top5":[{"rank":n+1,"codepoint":int(cp),"variant":label,"similarity_pct":round(score*100,2)}
            for n,(score,cp,label) in enumerate(ranking)],
    "high_shape_flag":ishigh,
    "status":"REVIEW_PRIORITY_NOT_VERIFIED" if ishigh else "ABSTAIN_AMBIGUOUS",
    "independent_complete_glyph":False})
with (O/"rankings.json").open("w",encoding="utf8") as f:json.dump(results,f,ensure_ascii=False,indent=2)
ranked=sorted(results,key=lambda a:(a["high_shape_flag"],a["best_similarity_pct"],a["margin_pct"]),reverse=True)
summary={"protocol":"MATCH-44","source":"Moleta original figures 4/5","reference_font_sha256":hashlib.sha256(font_bytes).hexdigest(),
 "catalog_size":len(catalog),"reference_masks":len(refs),"composite_candidates":len(results),
 "singletons":sum(x["number_fragments"]==1 for x in results),
 "two_fragment_composites":sum(x["number_fragments"]==2 for x in results),
 "high_shape_flags":sum(x["high_shape_flag"] for x in results),
 "top_examples":[{"figure":r["figure"],"member_ids":r["member_ids"],"similarity_pct":r["best_similarity_pct"],
     "margin_pct":r["margin_pct"],"variant":r["top5"][0]["variant"]} for r in ranked[:15]],
 "rule":{"min_similarity":.9,"min_margin":.08,"action":"ONLY_REVIEW_PRIORITY"},
 "independently_certified_signs":0,"accepted_readings":0,
 "limitations":["Joining nearby components can arbitrarily generate plausible letter-like shapes.",
                "Font templates are not physical epigraphic exemplars.",
                "Selected pairs are not independent glyphs or paleographic truth.",
                "High shape similarity not a correctness probability.",
                "Blind verification requires full glyph bounds and separate source image validation."]}
(O/"report.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf8")
assert summary["independently_certified_signs"]==0 and summary["accepted_readings"]==0
print("MATCH44",json.dumps({k:v for k,v in summary.items() if k!="limitations"},ensure_ascii=False))
