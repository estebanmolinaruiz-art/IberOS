#!/usr/bin/env python3
"""REVERSE-57: source-precise Write 26 SVG acquisition via Wikimedia direct canonical
paths (hashed as MediaWiki upload path). Respect HTTP 429; no fake substitutes.
"""
import io,json,time,hashlib,urllib.request,urllib.error,sys
from pathlib import Path
import numpy as np
from PIL import Image,ImageDraw
import cairosvg
P=Path(__file__).resolve().parent
sys.path.insert(0,str(P))
from bridge import from_write_page
ROOT=P.parents[1];O=P/"reverse57_results";O.mkdir(exist_ok=True)
values=from_write_page(ROOT/"site/write/index.html")
N=72
def norm(im):
 y,x=np.where(im)
 if not len(x):return None
 a=im[y.min():y.max()+1,x.min():x.max()+1].astype(np.uint8)
 scale=min((N-10)/max(a.shape[0],1),(N-10)/max(a.shape[1],1))
 a=np.array(Image.fromarray(a*255).resize((max(1,round(a.shape[1]*scale)),max(1,round(a.shape[0]*scale))),Image.Resampling.NEAREST))>0
 out=np.zeros((N,N),np.uint8)
 row=(N-a.shape[0])//2;col=(N-a.shape[1])//2
 out[row:row+a.shape[0],col:col+a.shape[1]]=a
 return out
records=[];arrays={}
for i,(value,name) in enumerate(values.items()):
 filename=name.replace(" ","_")
 digest=hashlib.md5(filename.encode("utf-8")).hexdigest()
 url=f"https://upload.wikimedia.org/wikipedia/commons/{digest[0]}/{digest[:2]}/{filename}"
 try:
  req=urllib.request.Request(url,headers={"User-Agent":"IberOS academic image audit/1.0 (noncommercial)", "Accept":"image/svg+xml"})
  with urllib.request.urlopen(req,timeout=12) as res:body=res.read(350_000)
  if b"<svg" not in body[:3000] or b"<!DOCTYPE" in body.upper():raise ValueError("not a safe SVG")
  raster=cairosvg.svg2png(bytestring=body,output_width=220,output_height=220)
  rgba=np.array(Image.open(io.BytesIO(raster)).convert("RGBA"))
  transparent=np.count_nonzero(rgba[:,:,3]==0)>.02*rgba[:,:,3].size
  mask=((rgba[:,:,3]>50) if transparent else (np.min(rgba[:,:,:3],axis=2)<155))
  normalized=norm(mask)
  if normalized is None or normalized.sum()<6:raise ValueError("raster yielded no nonempty sign")
  arrays["glyph_"+str(i)]=normalized
  records.append({"value":value,"name":name,"source_url":url,"sha256":hashlib.sha256(body).hexdigest(),
   "status":"DIRECT_SVG_OK","source_license":"PER_ASSET_CONFIRMATION_REQUIRED"})
  print("REVERSE57_FETCH",value,"OK",flush=True)
 except urllib.error.HTTPError as ex:
  records.append({"value":value,"name":name,"source_url":url,
    "status":"HTTP_ERROR","http_code":ex.code})
  print("REVERSE57_FETCH",value,"HTTP",ex.code,flush=True)
  if ex.code==429:
   print("REVERSE57_RATE_LIMIT_STOP: aborting further requests, preserve partial evidence.",flush=True)
   break
 except Exception as ex:
  records.append({"value":value,"name":name,"source_url":url,
   "status":"FETCH_OR_RENDER_FAILED","error":str(ex)[:160]})
  print("REVERSE57_FETCH",value,"FAILED",str(ex)[:80],flush=True)
 time.sleep(2.0)
if arrays:np.savez_compressed(O/"write_schematic_masks_ephemeral.npz",**arrays)
(O/"source_manifest.json").write_text(json.dumps(records,ensure_ascii=False,indent=2),encoding="utf-8")
report={"protocol":"REVERSE-57","expected_exact_write_graphics":len(values),
 "successful_exact_svg_shapes":len(arrays),"attempts":len(records),
 "rate_limit_abort":any(r.get("http_code")==429 for r in records),
 "source":"Wikimedia Commons direct canonical upload URLs with no API queries",
 "source_status":"EPHEMERAL_GRAPHICAL_ASSETS_NOT_ARCHAEOLOGICAL_GROUND_TRUTH",
 "licensing":"No global assumption that all 26 assets are CC0. The confirmed a2a SVG is CC0; check each asset.",
 "result":"No glyph with failed SVG download is substituted with a Cathalaunia glyph as if it were the same SVG."}
(O/"report.json").write_text(json.dumps(report,indent=2,ensure_ascii=False),encoding="utf-8")
print("REVERSE57",json.dumps(report,ensure_ascii=False))
