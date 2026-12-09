#!/usr/bin/env python3
"""REVERSE-54: short-lived raster reference-only research export.
No font binary. Exposes observed Cathalaunia glyph masks without claiming
that corresponding Write SVGs are identical or licensed as an edition.
"""
import json,csv,hashlib,sys
from pathlib import Path
import numpy as np
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
import atlas48_all_signs as atlas
from bridge import from_write_page
OUT=P/"reverse54_results";OUT.mkdir(exist_ok=True)
root=P.parents[1];values=from_write_page(root/"site/write/index.html")
catalog={}
for r in atlas.refs:
 v=r["value_candidate"]
 if v not in values:continue
 catalog[str(r["cp"])]={"value":v,"variant":r["source_variant_label"],
  "class":r["class"],"source_status":r["activation_status"]}
img={f"glyph_{r['cp']}":r["mask"].astype(np.uint8) for r in atlas.refs if str(r["cp"]) in catalog}
np.savez_compressed(OUT/"font_glyph_masks_research_only.npz",**img)
(OUT/"gallery_metadata.json").write_text(json.dumps(catalog,indent=2,ensure_ascii=False),encoding="utf-8")
(OUT/"write_values.json").write_text(json.dumps(values,indent=2,ensure_ascii=False),encoding="utf-8")
report={"protocol":"REVERSE-54",
 "reference_signary_font_sha256":atlas.report["signary_reference_sha256"],
 "write_values":len(values),"values_with_font":len(set(r["value"] for r in catalog.values())),
 "glyph_masks_exported":len(img),"missing":["ŕ"] if "ŕ" not in set(r["value"] for r in catalog.values()) else [],
 "constraint":"Glyph masks are transient research descriptors, not redistribution of font binary; do not copy source glyph assets into published website.",
 "target":"Run local reverse search against user-supplied lead photo without committing it to public GitHub."}
(OUT/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
print("REVERSE54",json.dumps(report,ensure_ascii=False))
