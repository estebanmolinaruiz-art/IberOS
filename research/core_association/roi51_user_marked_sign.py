#!/usr/bin/env python3
"""ROI-51: user-selected Iberian lead sign (second line, left fragment).
Compare only the traced photographic mask against all signary glyphs.
No image source copyright bytes redistributed; presegmented mask is a
low-resolution research measurement, with visible segmentation noise.
"""
from pathlib import Path
import cv2,numpy as np,sys,json,base64,zlib,urllib.request,hashlib,csv,io,time
from PIL import Image,ImageFont,ImageDraw
from scipy.ndimage import distance_transform_edt
from skimage.morphology import skeletonize
P=Path(__file__).resolve().parent
O=P/"roi51_results";O.mkdir(exist_ok=True)
root=P.parents[1]
# Segmentation: from source user-marked ROI, no drawing edits:
# unmarked original image left panel, second line, bbox x=175..315,y=162..460
# within 500x620 crop; background median31, Gaussian3, dark residual>32,
# connected components of >=4 pixels, resize preserving source aspect.
ENC="eNq1lD1Ow0AQhXe81trF4iSiiVCQjNKkoLBFk4IiKBQcI1YuYHGCMaGgQMjcaIEUQaLgCEHhABYnIEXm5wJx9Xn37ezMm7GNOc5TGBMR53oDTHygdM/0ZEqx339Ur6i4VXGEAVBxUJogMYW9OhuP3lrKIksHwdJ6DN8Ji6B1zE37Quzm/RHzsj9lvsnviSPI/3jdjjtie2o5ITuwXAC8RlwNNK5kP/FyJpbcsW/5LDWHQC4PU+LIbGpx93MrnlTKhwoppo+XkWgy6ZjLpAPOGzF3GAl3qkU/RkQ7POfCPrYyAUFKbzasSOBpJbah3AsPOce8WAnb1YL0aQLM3knlxqvZGDVtTXxdtpzEtOR58EX5zKcXRcNnt4XYv/7lu+BL2OKt5jHXZcIVJZFgKDn9EOo18S5MaB12OHmn2wAnFfuAaS2jrVmNPJqesD+TJLxRLKZ3vROO3yVDlM+uUF2t8Ej/iX+K7lTT"
raw=zlib.decompress(base64.b64decode(ENC))
mask=np.unpackbits(np.frombuffer(raw,dtype=np.uint8)).reshape(96,96).astype(np.uint8)
assert int(mask.sum())==563
N=96
catalog=list(csv.DictReader((root/"data/review/cathalaunia_signary_candidates_286_v1.csv").open(newline="",encoding="utf-8-sig")))
assert len(catalog)==286
fontdata=None
for _ in range(3):
 try:
  req=urllib.request.Request("https://cathalaunia.org/iber.ttf",headers={"User-Agent":"IberOS academic image audit/1.0"})
  fontdata=urllib.request.urlopen(req,timeout=18).read(2_000_000)
  if fontdata[:4] in (b"\x00\x01\x00\x00",b"OTTO",b"true"):break
 except Exception as e:print("SOURCE_FONT_RETRY",str(e)[:120],flush=True);time.sleep(2)
if fontdata is None:raise RuntimeError("Source signary font not available; no fabricated substitutes")
font=ImageFont.truetype(io.BytesIO(fontdata),size=210)
def norm(a):
 ys,xs=np.where(a>0)
 if not len(xs):return np.zeros((N,N),np.uint8)
 box=a[ys.min():ys.max()+1,xs.min():xs.max()+1]
 scale=min((N-14)/max(1,box.shape[0]),(N-14)/max(1,box.shape[1]))
 box=cv2.resize(box.astype(np.uint8),(max(1,int(round(box.shape[1]*scale))),
  max(1,int(round(box.shape[0]*scale)))),interpolation=cv2.INTER_NEAREST)
 out=np.zeros((N,N),np.uint8)
 y=(N-box.shape[0])//2;x=(N-box.shape[1])//2
 out[y:y+box.shape[0],x:x+box.shape[1]]=box
 return out
def render(cp):
 im=Image.new("L",(300,300),255)
 ImageDraw.Draw(im).text((35,10),chr(cp),font=font,fill=0)
 return norm((np.array(im)<160).astype(np.uint8))
refs=[]
for c in catalog:
 try:cp=int(c["unicode_decimal"])
 except:continue
 a=render(cp)
 if a.sum()>7:refs.append({"cp":cp,"name":c["source_variant_label"],"class":c["class"],
  "value":c["value_candidate"],"mask":a})
assert len(refs)==286
def clean(a,min_component):
 n,l,stats,_=cv2.connectedComponentsWithStats(a,8)
 out=np.zeros_like(a)
 for i in range(1,n):
  if stats[i,cv2.CC_STAT_AREA]>=min_component:out[l==i]=1
 return out
def sim(a,b):
 # Tolerate 1 pixel side shift for photographic noise, independently of absolute size.
 da=cv2.dilate(a,np.ones((3,3),np.uint8),iterations=1)
 db=cv2.dilate(b,np.ones((3,3),np.uint8),iterations=1)
 recall=np.count_nonzero(a&db)/max(1,np.count_nonzero(a))
 precision=np.count_nonzero(b&da)/max(1,np.count_nonzero(b))
 cover=2*recall*precision/max(.000001,recall+precision)
 sa=skeletonize(a.astype(bool))
 sb=skeletonize(b.astype(bool))
 if not sa.any() or not sb.any():return 0.
 d=(float(distance_transform_edt(~sa)[sb].mean())+float(distance_transform_edt(~sb)[sa].mean()))/2/N
 stroke=float(np.exp(-12*d))
 count1=np.count_nonzero(sa);count2=np.count_nonzero(sb)
 density=float(np.exp(-abs(np.log(max(1,count1)/max(1,count2)))*.32))
 return .45*cover+.40*stroke+.15*density
masks={"raw":mask,"speckle_6":clean(mask,6),"speckle_12":clean(mask,12)}
rows=[]
for r in refs:
 candidates=[]
 for mode,a in masks.items():
  for orientation,b in [("as_seen",r["mask"]),("mirrored",np.fliplr(r["mask"]).copy())]:
   v=sim(a,b)
   candidates.append({"score":v,"mask_variant":mode,"orientation":orientation})
 candidates.sort(key=lambda c:c["score"],reverse=True)
 # Conservative stability: score best separately on three photo-mask variations
 pervariant={mode:sorted([x for x in candidates if x["mask_variant"]==mode],
                   key=lambda a:a["score"],reverse=True)[0] for mode in masks}
 score=float(np.mean([x["score"] for x in pervariant.values()]))
 rows.append({"cp":r["cp"],"variant":r["name"],"class":r["class"],"editorial_value":r["value"],
  "mean_geometric_pct":round(score*100,2),"best_individual_pct":round(candidates[0]["score"]*100,2),
  "orientation":candidates[0]["orientation"],
  "segmentation_scores_pct":{k:round(v["score"]*100,2) for k,v in pervariant.items()},
  "unstable_segmentation":bool(max(x["score"] for x in pervariant.values())-min(x["score"] for x in pervariant.values())>.12)})
rows.sort(key=lambda x:x["mean_geometric_pct"],reverse=True)
def panel(r,position):
 b=next(x["mask"] for x in refs if x["cp"]==r["cp"])
 if r["orientation"]=="mirrored":b=np.fliplr(b).copy()
 # compare derived raw photo mask against reference: exact same canvas, unlike images with retouched lines.
 a=masks["speckle_6"]
 over=np.zeros((N,N,3),dtype=np.uint8)
 both=(a>0)&(b>0)
 over[(a>0)&~both]=[25,210,232]
 over[(b>0)&~both]=[234,47,45]
 over[both]=[255,255,255]
 canvas=Image.new("RGB",(500,180),(250,250,250))
 dr=ImageDraw.Draw(canvas)
 canvas.paste(Image.fromarray(a*255).convert("RGB").resize((140,140),Image.Resampling.NEAREST),(10,22))
 canvas.paste(Image.fromarray(b*255).convert("RGB").resize((140,140),Image.Resampling.NEAREST),(175,22))
 canvas.paste(Image.fromarray(over).resize((140,140),Image.Resampling.NEAREST),(340,22))
 dr.text((10,5),f"ROI-01 vs {r['variant']} - rank {position} - {r['mean_geometric_pct']}%",fill=(10,10,10))
 dr.text((10,166),"Trazo extraido",fill=(20,20,20))
 dr.text((175,166),"Signario",fill=(20,20,20))
 dr.text((340,166),"Superposicion",fill=(20,20,20))
 return canvas
# top five unique image codepoints, no editorial-value collapse
for rank,r in enumerate(rows[:5],1):
 panel(r,rank).save(O/f"roi51_top{rank}_{r['cp']}.png",optimize=True)
collage=Image.new("RGB",(500,180*5),(245,245,245))
for i,r in enumerate(rows[:5]):
 collage.paste(panel(r,i+1),(0,i*180))
collage.save(O/"roi01_top5_superposiciones.png",optimize=True)
Image.fromarray(mask*255).resize((384,384),Image.Resampling.NEAREST).save(O/"roi01_mask_photo_extracted.png")
report={"protocol":"ROI-51","user_selected_region":"second line left fragment lead; from manually yellow-marked ROI",
 "original_photo_crop":"source original clean, not a reconstruction; user photo mark excluded",
 "cropping":"from preexisting clean ROI panel 500x620, x=175..315 y=162..460; includes possible neighboring fragments",
 "mask_origin":"median-background subtraction, threshold, preserve shape, small-component noise filtering",
 "catalogue_total":len(catalog),"rendered_references":len(refs),"comparisons_including_segmentations_reflections":len(refs)*6,
 "source_signary_font_sha256":hashlib.sha256(fontdata).hexdigest(),
 "source_segmentation_uncertain":True,"sign_complete_proven":False,
 "top_five":rows[:5],"accepted_phonetic_identifications":0,
 "caution":"Percent is relative raster geometry, not archaeological probability. Original close-up has overlap/background noise; no editorial validation."}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
(O/"rankings_286.json").write_text(json.dumps(rows,indent=2,ensure_ascii=False),encoding="utf-8")
print("ROI51",json.dumps({k:v for k,v in report.items() if k not in ("top_five",)},ensure_ascii=False))
print("TOP5",json.dumps(rows[:5],ensure_ascii=False))
