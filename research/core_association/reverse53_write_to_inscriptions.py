#!/usr/bin/env python3
"""REVERSE-53: start from each IberOS-Write sign value, search actual inscription.
Scientific status: candidate proposals, not glyphs independently authenticated.
"""
import json,csv,hashlib,sys
from pathlib import Path
import cv2,numpy as np
from skimage.morphology import skeletonize
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from bridge import from_write_page
# ATLAS-48 reruns immutable external source gate, obtains original signary render shapes
import atlas48_all_signs as atlas
OUT=P/"reverse53_results";OUT.mkdir(exist_ok=True)
ROOT=P.parents[1]
write=from_write_page(ROOT/"site/write/index.html")
assert len(write)==26
# Registry includes 26 base values and every font form tagged with same source value.
# Do NOT use phonetic values to rank image regions: grouping only.
group={v:[r for r in atlas.refs if r["value_candidate"]==v] for v in write}
audit={"value_no_source_shape":[v for v in write if not group[v]]}
# Source-connected components as previously audited; no editorial transliteration used
rois=[]
source_count={}
for fig in [4,5]:
 path=atlas.S/f"moleta_fig{fig}_candidate_zone.png"
 gray=cv2.imread(str(path),0);assert gray is not None
 for k,box,img,area in atlas.candidates(gray):
  f=atlas.features(img)
  height=box[3]-box[1];width=box[2]-box[0]
  # Endpoints/junctions from 72 px normalized skeleton are noisy; these are triage only.
  bbox_ratio=max(width,height)/max(1,min(width,height))
  flag="ISOLATED_LINE_NONDIAGNOSTIC" if ((f["ep"]<=2 and f["jun"]==0) or bbox_ratio>8) else "REGION_NOT_VALIDATED_AS_COMPLETE_SIGN"
  rois.append({"id":f"MOL-F{fig}-C{k:04d}","figure":fig,"component":k,"box":box,
               "feature":f,"mirror":atlas.features(np.fliplr(img).copy()),
               "geometry_flag":flag,"area":area,"bbox_ratio":round(bbox_ratio,2)})
  source_count[f"Moleta_fig{fig}"]=source_count.get(f"Moleta_fig{fig}",0)+1
assert len(rois)==188
# The reverse index is independent for each sign value. A rank of 1 in a group
# doesn't establish a true inscription: even decoys have a best candidate.
records=[];scores=[]
for value,filename in write.items():
 variants=group[value]
 candidates=[]
 for roi in rois:
  best=None
  for ref in variants:
   score,stroke,cover=atlas.compare(roi["feature"],ref)
   flipped,_,_=atlas.compare(roi["mirror"],ref)
   orient="mirrored" if flipped>score else "as_seen"
   score=max(score,flipped)
   if best is None or score>best["score"]:
    best={"score":float(score),"codepoint":int(ref["cp"]),"variant":ref["source_variant_label"],
     "orientation":orient,"source_class":ref["class"],"source_status":ref["activation_status"]}
  if best:
   candidates.append({**best,"image_id":roi["id"],"figure":roi["figure"],
      "component":roi["component"],"bbox":roi["box"],
      "geometry_flag":roi["geometry_flag"],"bbox_ratio":roi["bbox_ratio"]})
 candidates.sort(key=lambda t:t["score"],reverse=True)
 # Keep top candidates, including those marked fragments, for accountable review
 for c in candidates:
  c["score_pct"]=round(100*c.pop("score"),2)
  c["status"]="ABSTAIN_NOT_VERIFIED_GLYPH"
 # Also rank by conservative structural acceptability; never claim it verifies a glyph
 nonsimple=[c for c in candidates if c["geometry_flag"]!="ISOLATED_LINE_NONDIAGNOSTIC"]
 record={"write_value":value,"write_svg_name":filename,"font_variant_count":len(variants),
  "source_codepoints":[int(r["cp"]) for r in variants],
  "search_objects":["Moleta del Remei (one physical object; photograph fig4 + editorial drawing fig5)"],
  "candidate_regions":len(candidates),"top5_all":candidates[:5],
  "top5_nonstraight":nonsimple[:5],
  "source_sha256":atlas.report["source_figures"],
  "validated_occurrences":0,"independent_holdout_accuracy":None,
  "status":"REVIEW_OR_ABSTAIN_ONLY"}
 records.append(record)
 scores.extend([{"write_value":value,**x} for x in candidates])
 print("REVERSE53_VALUE",value,"variants",len(variants),"images",len(candidates),
       "top",record["top5_all"][0]["score_pct"] if candidates else "MISSING",flush=True)
(OUT/"reverse_index_26_write.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
with (OUT/"review_queue_26x188.csv").open("w",newline="",encoding="utf-8") as f:
 fields=["write_value","image_id","figure","component","bbox","codepoint","variant","orientation","source_class",
         "geometry_flag","bbox_ratio","score_pct","status"]
 w=csv.DictWriter(f,fieldnames=fields,extrasaction="ignore");w.writeheader()
 for r in scores:
  w.writerow({**r,"bbox":json.dumps(r["bbox"])})
summary={"protocol":"REVERSE-53","direction":"IBEROS_WRITE_SIGN -> ARCHAEOLOGICAL_IMAGE_REGION",
 "write_values_total":len(write),"values_with_font_variants":sum(bool(v) for v in group.values()),
 "values_missing_shapes":audit["value_no_source_shape"],
 "total_renderable_font_shapes":len(atlas.refs),
 "total_connected_component_regions":len(rois),"total_value_to_region_trials":len(scores),
 "source_images":source_count,
 "physical_object_count":1,
 "max_five_results_saved_for_each_value":True,
 "source_font_sha256":atlas.report["signary_reference_sha256"],
 "scientifically_validated_image_matches":0,
 "independent_prediction_accuracy":None,
 "limitations":["One physical object cannot establish generalisation to other surfaces such as lead tablets.",
 "Source photographs and editorial drawing show one piece, not independent samples.",
 "Source candidates are connected pixel components, not independently delineated complete signs.",
 "Many 286 catalogued typographic variants are ambiguous and cannot be promoted as readings.",
 "Top matches are relative rankings even for impossible inputs. All remain ABSTAIN.",
 "No synthetic 'training success' is counted as a real inscription recognition."],
 "next_action":"Add authenticated original archaeological images from distinct objects and curated per-sign boxes; compare detector to independent paleographic readings."}
(OUT/"report.json").write_text(json.dumps(summary,ensure_ascii=False,indent=2),encoding="utf-8")
print("REVERSE53_REPORT",json.dumps({k:v for k,v in summary.items() if k!="limitations"},ensure_ascii=False))
