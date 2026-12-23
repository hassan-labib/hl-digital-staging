#!/usr/bin/env python3
"""Add noindex to generated HTML pages and keep production CNAME out of preview."""
from pathlib import Path
import re

root = Path("_site")
html_files = sorted(root.rglob("*.html"))
if not html_files:
    raise SystemExit("No generated HTML pages found; refusing to deploy an unprotected preview")
robots_meta = re.compile(r"<meta\b(?=[^>]*\bname\s*=\s*([\"'])robots\1)[^>]*>", re.IGNORECASE)
head_tag = re.compile(r"<head\b[^>]*>", re.IGNORECASE)
verification_token = re.compile(r"google-site-verification:\s+([A-Za-z0-9_-]+\.html)\s*\Z")
protected = []
preserved_verification = []
for page in html_files:
    text = page.read_text(encoding="utf-8")
    heads = list(head_tag.finditer(text))
    if not heads:
        token = verification_token.fullmatch(text)
        if token and token.group(1) == page.name:
            # Google's verification file must remain byte-for-byte unchanged.
            preserved_verification.append(page)
            continue
        raise SystemExit(f"No HTML head and not an intact Search Console token in {page}; refusing to deploy")
    if len(heads) != 1:
        raise SystemExit(f"Expected one head element in {page}; refusing to deploy")
    text = robots_meta.sub("", text)
    head = head_tag.search(text)
    text = text[:head.end()] + '\n<meta name="robots" content="noindex,follow">' + text[head.end():]
    page.write_text(text, encoding="utf-8")
    protected.append(page)

cname = root / "CNAME"
if cname.exists():
    cname.unlink()

# Validate the actual deploy artifact before GitHub uploads it.
for page in protected:
    text = page.read_text(encoding="utf-8")
    tags = list(robots_meta.finditer(text))
    if len(tags) != 1 or not re.search(r"content\s*=\s*[\"']noindex\b", tags[0].group(0), re.IGNORECASE):
        raise SystemExit(f"No single robots noindex directive in generated page {page}")
for page in preserved_verification:
    token = verification_token.fullmatch(page.read_text(encoding="utf-8"))
    if not token or token.group(1) != page.name:
        raise SystemExit(f"Search Console verification resource changed: {page}")
if len(protected) + len(preserved_verification) != len(html_files):
    raise SystemExit("Not all generated HTML files were accounted for")
if cname.exists():
    raise SystemExit("Production CNAME must not be present in the preview artifact")
print(f"Protected {len(protected)} HTML pages with robots noindex; preserved {len(preserved_verification)} exact Search Console token(s); removed preview CNAME")
