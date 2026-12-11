# Production Guardrails, QA Verification & Brand Memory

Battle-tested operational guardrails distilled from real AI-generation production failures.

---

## 1. Cost-Gating & Idempotency (Zero Double-Billing)

1. **Single-Submission Approval**: Every billable image/video generation approval covers **one submission attempt**. Show workflow, live-verified model, resolution, aspect ratio, duration/count, and reference roles before submitting.
2. **Never Auto-Retry Non-Idempotent Jobs**:
   - On network timeout, socket disconnect, or incomplete read: **DO NOT resubmit**. First poll the provider's task status (`kling-ai:query_tasks`, `invideo:status`, or inspect the running Lovart canvas card).
   - If no task ID was returned (ambiguous creation state): report the observed error and unknown billing state to the user and **stop**.
   - If a task explicitly fails or rejects a reference: diagnose why (moderation vs. invalid param vs. quota), present the revised settings, and obtain **fresh user approval** before submitting again. Never retry the exact same rejected reference asset.

---

## 2. Silent-Failure, Resolution-Downgrade & No-Op QA

A status of `"done"` or HTTP 200 does **not** guarantee usable output. Run these local checks on downloaded assets before delivery (replacing paths as needed):

```bash
python3 - <<'PY'
import hashlib, os, sys
from PIL import Image

def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

def check_image(path, source_path=None, min_long_edge=0, require_alpha=False):
    im = Image.open(path)
    w, h = im.size
    print(f"{path}: {w}x{h} mode={im.mode} bytes={os.path.getsize(path)}")
    if source_path and os.path.exists(source_path):
        assert sha256(path) != sha256(source_path), f"NO-OP DETECTED: {path} is byte-identical to {source_path}"
    if min_long_edge:
        assert max(w, h) >= min_long_edge, f"RESOLUTION DOWNGRADE: {w}x{h} < {min_long_edge}px long edge"
    if require_alpha:
        assert im.mode in ("RGBA", "LA"), f"MISSING ALPHA: mode={im.mode}"
        a_min, a_max = im.getchannel("A").getextrema()
        assert a_min == 0 and a_max > 0, f"OPAQUE ALPHA: range={(a_min, a_max)}"

# Example calls:
# check_image("outputs/shoe_nobg.png", source_path="shoe.png", require_alpha=True)
# check_image("outputs/hero_4k.png", source_path="hero_raw.png", min_long_edge=3840)
PY
```

### Mandatory Multimodal Inspection Checklist
- **Visual look**: Open downloaded PNG/JPG or video keyframes via `read_file` — URLs, status codes, and filenames never replace actually looking at the asset.
- **Hardware & Brand Fidelity**: Compare logos, product geometry, buttons/lenses, and colorway directly against source references.
- **Cutout Backdrop Test**: Inspect transparent cutouts against both pure light and dark surfaces for haloing, clipped hair/laces, or fake checkerboard patterns.
- **Safe-Zone & Typography**: Check Chinese/English legibility, zero truncation/overlap, and safe-zone compliance (especially YouTube `1546×423px` center band and livestream transparent center).
- **Rejection Transparency**: If a provider returns any `failures` array, dropped reference, or fallback model substitution, report the exact discrepancy honestly — never claim a clean success.

---

## 3. Project Brand Memory (`BRAND.md` + `creative-manifest.json`)

Persist approved campaign state inside the project (e.g., `.creative/` or project root) so subsequent turns and campaigns reuse locked identity instead of drifting:

```json
{
  "project": "Flagship Action Camera Launch",
  "brand_doc": "BRAND.md",
  "lovart_project_url": "https://www.lovart.ai/canvas?projectId=...",
  "canva_brand_kit_id": "...",
  "kling_elements": [
    { "name": "camera-hero", "element_id": "...", "source_sha256": "..." }
  ],
  "locked_assets": [
    {
      "role": "hero_product_4k",
      "provider": "lovart_canvas_upscale",
      "path": "outputs/hero_4k.png",
      "dimensions": "3840x2160",
      "verified_visual": true
    }
  ]
}
```
