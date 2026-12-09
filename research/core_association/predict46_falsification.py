#!/usr/bin/env python3
"""PREDICT-46: freeze image-only MATCH45 rankings and stress-test all six high scores.
No editorial labels are used; abstain where shapes are near-lines or unverified.
"""
import json,csv,subprocess,sys,hashlib
from pathlib import Path
import cv2,numpy as np
from skimage.morphology import skeletonize
P=Path(__file__).resolve().parent
S=P/"segment34_results";M=P/"match45_results";O=P/"predict46_results";O.mkdir(exist_ok=True)
if not (M/"point_rankings.json").exists():
 subprocess.run([sys.executable,str(P/"match45_stroke_points.py")],check=True)
raw=json.loads((M/"point_rankings.json").read_text(encoding="utf-8"))
mreport=json.loads((M/"report.json").read_text(encoding="utf-8"))
assert len(raw)>100 and mreport["reference_forms"]>100
assert mreport["accepted_readings"]==0 and mreport["reference_status"]=="AVAILABLE"
top=[r for r in raw if r["priority_only"]]
rows=[]
def box_geometry(img,b):
 x0,y0,x1,y1=b
 crop=img[y0:y1,x0:x1]
 bw=x1-x0;bh=y1-y0
 _,binary=cv2.threshold(img,0,255,cv2.THRESH_BINARY_INV+cv2.THRESH_OTSU)
 part=binary[y0:y1,x0:x1]
 ys,xs=np.where(part>0)
 if len(xs)==0:return {"linearity":0.0,"aspect_ratio":0.0,"pixels":0}
 # Use covariance PCA to flag straight-line shapes: near all mass on one axis
 pts=np.column_stack([xs,ys]).astype(float)
 if len(pts)>=3:
  vals=np.linalg.eigvalsh(np.cov(pts,rowvar=False))
  linearity=1-float(vals[0]/max(vals[1],1e-8))
 else:linearity=1.
 return {"linearity":round(linearity,4),"aspect_ratio":round(max(bw,bh)/max(1,min(bw,bh)),4),
         "pixels":len(xs)}
for r in raw:
 fig=r["figure"];img=cv2.imread(str(S/f"moleta_fig{fig}_candidate_zone.png"),0)
 geometry=box_geometry(img,r["bbox"])
 # Conservative decision rejects high shape-score pairs if all evidence is single connected
 # component and topology is a 2-end straight/near-straight stroke.
 straight=geometry["linearity"]>.97 or geometry["aspect_ratio"]>=6
 simple=r["endpoints"]<=2 and r["junctions"]==0
 suspect=straight or simple
 if r["priority_only"]:
  reason="SIMPLE_STROKE_NON_DIAGNOSTIC" if suspect else "GRAPHICAL_PRIORITY_UNVALIDATED"
 else:reason="BELOW_PRE_REGISTERED_GEOMETRY_THRESHOLD"
 rows.append({"id":r["id"],"figure":fig,"component":r["component"],
   "bbox":r["bbox"],"best_variant":r["top_five"][0]["variant"] if r["top_five"] else None,
   "orientation":r["top_five"][0]["orientation"] if r["top_five"] else None,
   "geometry_similarity_pct":r["best_similarity_pct"],"margin_pct":r["second_margin_pct"],
   "endpoints":r["endpoints"],"junctions":r["junctions"],
   **geometry,
   "passed_match45_threshold":r["priority_only"],
   "suspect_simple_stroke":suspect,
   "decision":"ABSTAIN_NOT_VERIFIED",
   "reason":reason,
   "hypothesis_locked_before_editorial_review":True,
   "reading_confidence":None})
counts={"all":len(rows),"above_raw_threshold":sum(r["passed_match45_threshold"] for r in rows),
 "above_threshold_simple_stroke":sum(r["passed_match45_threshold"] and r["suspect_simple_stroke"] for r in rows),
 "above_threshold_complex":sum(r["passed_match45_threshold"] and not r["suspect_simple_stroke"] for r in rows)}
# Important: intentionally keep all raw matches in frozen predictions, including those tagged as spurious.
with (O/"frozen_predictions.json").open("w",encoding="utf-8") as f:json.dump(rows,f,ensure_ascii=False,indent=2)
with (O/"review_queue.csv").open("w",encoding="utf8",newline="") as f:
 fields=["id","figure","component","bbox","best_variant","orientation","geometry_similarity_pct","margin_pct","endpoints","junctions","linearity","aspect_ratio","passed_match45_threshold","suspect_simple_stroke","decision","reason"]
 writer=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");writer.writeheader()
 writer.writerows(sorted(rows,key=lambda a:(a["passed_match45_threshold"],a["geometry_similarity_pct"]),reverse=True))
manifest={"protocol":"PREDICT-46","source_run":"47875389776","reference_forms":mreport["reference_forms"],
 "component_count":len(rows),"counts":counts,
 "frozen_hypothesis_file":"frozen_predictions.json",
 "mode":"no editorial labels or archaeological glyph identities used during matching or gating",
 "thresholds":{"similarity_pct":90,"unique_variant_margin_pct":8,"linearity_flag_above":.97,"aspect_ratio_flag_at_least":6,
 "simple_stroke_flag":"endpoints<=2 AND junctions==0"},
 "source_reference_font_sha256":mreport["reference_font_sha256"],
 "scientifically_validated_signs":0,
 "predictions_are_exploratory_not_blind_prospective":True,
 "warning":"The simple-stroke filter is a post-hoc diagnostic motivated by MATCH-45 results, not a pre-registered independent accuracy measure. No signs have been visually adjudicated independently. A higher score does not establish a phonetic value."}
(O/"report.json").write_text(json.dumps(manifest,ensure_ascii=False,indent=2),encoding="utf8")
print("PREDICT46",json.dumps(manifest,ensure_ascii=False))
print("PRIORITIES",json.dumps([r for r in rows if r["passed_match45_threshold"]],ensure_ascii=False))
