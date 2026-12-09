#!/usr/bin/env python3
"""MATCH-43: candidate-by-candidate matching against actually rendered Cathalaunia glyph shapes.
Scores are shape similarity percentages, NOT calibrated correctness probabilities.
No phonetic labels consulted for ranking.
"""
from pathlib import Path
import cv2,numpy as np,csv,json,urllib.request,hashlib,subprocess,sys,re
from PIL import Image,ImageFont,ImageDraw
P=Path(__file__).resolve().parent
SRC=P/"segment34_results";OUT=P/"match43_results";OUT.mkdir(exist_ok=True)
if not all((SRC/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
FONT_URL="https://cathalaunia.org/iber.ttf"
CATALOG=Path("data/review/cathalaunia_signary_candidates_286_v1.csv")
if not CATALOG.exists():raise RuntimeError("Run from repository root")
with CATALOG.open(encoding="utf-8-sig",newline="") as f:catalog=list(csv.DictReader(f))
assert len(catalog)==286
font_bytes=urllib.request.urlopen(urllib.request.Request(FONT_URL,headers={"User-Agent":"IberOS academic image comparison"}),timeout=30).read(2000000)
if len(font_bytes)<1000 or len(font_bytes)>2_000_000 or font_bytes[:4] not in (b"\x00\x01\x00\x00",b"OTTO",b"true"):
 raise RuntimeError("Official font unavailable or not a valid sfnt; refuse synthetic font fallback")
# Keep font temporarily inside Actions working directory only, DO NOT output as artifact.
font_path=OUT.parent/".cathalaunia_iber_temp.ttf";font_path.write_bytes(font_bytes)
ft=ImageFont.truetype(str(font_path),size=110)
def normalize(binary,size=48):
 loc=cv2.findNonZero((binary>0).astype("uint8"))
 if loc is None:return np.zeros((size,size),dtype="uint8")
 x,y,w,h=cv2.boundingRect(loc)
 a=binary[y:y+h,x:x+w]
 # preserve shape aspect but allow small dilation and position shifts
 scale=min((size-8)/max(1,w),(size-8)/max(1,h))
 a=cv2.resize(a,(max(1,round(w*scale)),max(1,round(h*scale))),interpolation=cv2.INTER_NEAREST)
 out=np.zeros((size,size),dtype="uint8")
 oy=(size-a.shape[0])//2;ox=(size-a.shape[1])//2
 out[oy:oy+a.shape[0],ox:ox+a.shape[1]]=a
 return out
def render(cp):
 img=Image.new("L",(170,170),255);ImageDraw.Draw(img).text((22,8),chr(cp),font=ft,fill=0)
 raw=np.array(img)
 glyph=(raw<160).astype("uint8")
 return normalize(glyph)
def feature(img):
 # Binary silhouette, edge and simple topological features; high sensitivity to fragmentation
 a=(img>0).astype("uint8")
 d=cv2.distanceTransform(1-a,cv2.DIST_L2,3)
 contour=cv2.Canny(a*255,60,180)>0
 return a,contour,d
def similarity(a,b):
 # symmetric tolerance of up to 2px for strokes
 x,_,_=feature(a);y,_,_=feature(b)
 if x.sum()==0 or y.sum()==0:return 0
 kk=np.ones((3,3),np.uint8)
 xx=cv2.dilate(x,kk); yy=cv2.dilate(y,kk)
 cover1=(xx & y).sum()/max(1,y.sum())
 cover2=(yy & x).sum()/max(1,x.sum())
 # stroke coverage harmonic mean; penalize excessive blank padding and extra strokes
 overlap=2*cover1*cover2/max(1e-10,cover1+cover2)
 density_ratio=min(x.sum(),y.sum())/max(x.sum(),y.sum())
 return float(.82*overlap+.18*density_ratio)
valid=[]
for row in catalog:
 try:cp=int(row["unicode_decimal"])
 except ValueError:continue
 if row["class"] in ("OTHER_OR_SPECIAL","NEEDS_MANUAL_REVIEW"):continue
 mask=render(cp)
 if mask.sum()<8:continue
 valid.append({"codepoint":cp,"variant":row["source_variant_label"],
   "editorial_candidate":row["value_candidate"],"activation":row["activation_status"],
   "source_url":row["source_url"],"mask":mask})
assert len(valid)>=100, "Too few genuine signary silhouettes; stop instead of fabricate"
def detect_boxes(img):
 h,w=img.shape
 _,bin=cv2.threshold(img,0,255,cv2.THRESH_BINARY_INV|cv2.THRESH_OTSU)
 _,_,stats,_=cv2.connectedComponentsWithStats(bin,8)
 return [(int(x),int(y),int(x+dx),int(y+dy)) for x,y,dx,dy,n in stats[1:]
   if n>=8 and dx>=2 and dy>=3 and dx<.6*w and dy<.6*h and dx*dy<.11*w*h
   and x>=4 and y>=4 and x+dx<w-4 and y+dy<h-4]
results=[];source_sha={}
for fig in [4,5]:
 src=SRC/f"moleta_fig{fig}_candidate_zone.png"
 gray=cv2.imread(str(src),0); source_sha[str(fig)]=hashlib.sha256(src.read_bytes()).hexdigest()
 for k,(x0,y0,x1,y1) in enumerate(detect_boxes(gray)):
  # Add padding, making unknown fragments even less likely to match tightly.
  pad=2;crop=gray[max(0,y0-pad):min(gray.shape[0],y1+pad),max(0,x0-pad):min(gray.shape[1],x1+pad)]
  mask=normalize((crop<160).astype("uint8"))
  sims=sorted(((similarity(mask,x["mask"]),x) for x in valid),key=lambda p:p[0],reverse=True)
  top=[{"rank":i+1,"codepoint":x["codepoint"],"variant":x["variant"],
        "shape_similarity_pct":round(v*100,2),"label_status":"SOURCE_LABEL_UNVALIDATED"}
       for i,(v,x) in enumerate(sims[:5])]
  # high shape similarity alone cannot prove text/complete glyph; don't accept any.
  top1=sims[0][0];margin=top1-sims[1][0]
  tier="HIGH_SHAPE_MATCH_UNVERIFIED" if top1>=.90 and margin>=.08 else "ABSTAIN_AMBIGUOUS_OR_LOW"
  results.append({"candidate":f"MOL43-F{fig}-C{k+1:04d}","figure":fig,"bbox":[x0,y0,x1,y1],
     "best_shape_similarity_pct":round(top1*100,2),"margin_over_second_pct":round(margin*100,2),
     "ranking":top,"geometric_tier":tier,
     "final_decision":"ABSTAIN_NOT_PALAEO_GRAPHICALLY_VALIDATED",
     "confidence_percent":None,"independent_complete_glyph":False})
# Internal synthetic self-retrieval control: embeddings show whether the matcher can identify glyph art,
# not if archaeological photographs are recognized correctly.
tests=[]
for v in valid:
 seq=sorted(((similarity(v["mask"],x["mask"]),x["codepoint"]) for x in valid),
            key=lambda p:p[0],reverse=True)
 tests.append({"query_codepoint":v["codepoint"],"best":seq[0][1],
               "score":round(seq[0][0],5),"ties":sum(abs(seq[0][0]-s)<1e-5 for s,_ in seq)})
with (OUT/"candidate_rankings.json").open("w",encoding="utf8") as f:json.dump(results,f,ensure_ascii=False,indent=2)
report={"protocol":"MATCH-43","font_url":FONT_URL,"font_sha256":hashlib.sha256(font_bytes).hexdigest(),
 "font_written_to_output":False,"catalog_entries":len(catalog),"rendered_reference_forms":len(valid),
 "source_images_sha256":source_sha,"candidates_compared":len(results),
 "top_five_each":True,"high_shape_matches_not_validated":sum(x["geometric_tier"]=="HIGH_SHAPE_MATCH_UNVERIFIED" for x in results),
 "independent_confirmed_glyphs":0,"accepted_readings":0,
 "self_retrieval_exact_rate":round(sum(t["best"]==t["query_codepoint"] for t in tests)/len(tests),4),
 "duplicate_silhouettes":sum(t["ties"]>1 for t in tests),
 "threshold":{"shape_similarity":.90,"margin":.08,"action":"FLAG_FOR_HUMAN_REVIEW_NOT_AUTOMATIC_READING"},
 "score_is_calibrated_probability":False,
 "warnings":["Font silhouettes are editorial typographic conventions, not photographed historical glyph ground truth.",
 "Component candidates are NOT proven whole signs; partial strokes may score highly.",
 "High percentage means geometric likeness only; no empirical paleographic calibration.",
 "The same artifact is never used as independent training and test; glyph names not used for sorting.",
 "No font distribution in artifacts."]}
(OUT/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
font_path.unlink(missing_ok=True)
assert len(results)>0 and report["accepted_readings"]==0 and report["font_written_to_output"] is False
print("MATCH43",json.dumps({k:v for k,v in report.items() if k!="warnings"},ensure_ascii=False))
print("TOP_SAMPLES",json.dumps([{k:r[k] for k in ("candidate","best_shape_similarity_pct","margin_over_second_pct","ranking","final_decision")} for r in results[:8]],ensure_ascii=False))
