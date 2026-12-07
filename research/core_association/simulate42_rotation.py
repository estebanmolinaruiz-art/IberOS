"""SIM42: compare rotated-source component boxes after inverse geometric registration.
SIM41 matched absolute pixel coordinates and therefore unfairly penalized known rotation.
"""
from pathlib import Path
import cv2,numpy as np,sys,subprocess,csv,json
P=Path(__file__).resolve().parent;S=P/"segment34_results";O=P/"sim42_results";O.mkdir(exist_ok=True)
if not all((S/f"moleta_fig{i}_candidate_zone.png").exists() for i in [4,5]):
 subprocess.run([sys.executable,str(P/"segment34_moleta_roi.py")],check=True)
from simulate41_main import detect,match
rng=np.random.default_rng(420526);rows=[]
def inverse_bbox(box,M):
 # M maps source->rotated. Inverting maps detected rotated corners into original coords.
 A=cv2.invertAffineTransform(M)
 x0,y0,x1,y1=box
 corners=np.array([[x0,y0,1],[x0,y1,1],[x1,y0,1],[x1,y1,1]],dtype=float)
 orig=corners@A.T
 return (int(round(orig[:,0].min())),int(round(orig[:,1].min())),
         int(round(orig[:,0].max())),int(round(orig[:,1].max())))
for fig in [4,5]:
 img=cv2.imread(str(S/f"moleta_fig{fig}_candidate_zone.png"),0);h,w=img.shape;original=detect(img)
 for angle in [-1,1]:
  M=cv2.getRotationMatrix2D((w/2,h/2),angle,1)
  for rep in range(12):
   noisy=np.uint8(np.clip(img.astype(float)+rng.normal(0,2,img.shape),0,255))
   warped=cv2.warpAffine(noisy,M,(w,h),borderValue=255)
   found=detect(warped)
   uncorrected=match(original,found)
   corrected=match(original,[inverse_bbox(b,M) for b in found])
   rows.append({"figure":fig,"angle":angle,"rep":rep,"source_count":len(original),
    "rotated_count":len(found),"uncorrected":uncorrected,"corrected":corrected,
    "uncorrected_fraction":uncorrected/max(1,len(original)),
    "corrected_fraction":corrected/max(1,len(original))})
with (O/"trials.csv").open("w",newline="",encoding="utf-8") as f:
 wr=csv.DictWriter(f,fieldnames=rows[0].keys());wr.writeheader();wr.writerows(rows)
summary=[]
for fig in [4,5]:
 for angle in [-1,1]:
  rr=[x for x in rows if x["figure"]==fig and x["angle"]==angle]
  a=np.array([x["uncorrected_fraction"] for x in rr]);b=np.array([x["corrected_fraction"] for x in rr])
  summary.append({"figure":fig,"angle":angle,"n":len(rr),
    "uncorrected_mean":round(float(a.mean()),4),"corrected_mean":round(float(b.mean()),4),
    "change":round(float((b-a).mean()),4)})
report={"protocol":"SIM42","source":"same Moleta figures as SIM41","n_trials":len(rows),
 "method":"known simulated 1-degree rotation inverted on candidate bounding boxes; original image untouched",
 "comparison_metric":"greedy one-to-one bbox IoU>=0.5",
 "caution":["known inverse transform is supplied by simulator and is NOT automatically inferred from archaeological photos",
           "bbox axis alignment after inverse transform introduces rounding and inflation",
           "no paleographic sign identity established"],
 "independent_confirmed_glyphs":0,"summary":summary}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf8")
assert len(rows)==48 and report["independent_confirmed_glyphs"]==0
print("SIM42",json.dumps(summary,ensure_ascii=False))
