#!/usr/bin/env bash
# Builds the deployable artifact into ./_site.
# Used by the Pages workflow and runnable locally so what is verified is what ships.
set -euo pipefail
cd "$(dirname "$0")/../.."
python3 .github/scripts/seo-content.py

rm -rf _site
for f in *.png.b64; do base64 -d "$f" > "${f%.b64}"; done
mkdir -p _site

for f in *.html *.svg *.png *.jpg *.js *.webmanifest robots.txt sitemap.xml sitemap-pages.xml CNAME; do
 [ -e "$f" ] && cp "$f" _site/
done

for sv in ai-video social-media website-development mobile-app-development design-branding coloring-book-design marketing-automation; do
 mkdir -p "_site/services/$sv" "_site/ar/services/$sv"
 cp "services/$sv/index.html" "_site/services/$sv/index.html"
 cp "ar/services/$sv/index.html" "_site/ar/services/$sv/index.html"
done

for pg in about work quote gallery support contact privacy terms books; do
 mkdir -p "_site/$pg" "_site/ar/$pg"
 cp "$pg/index.html" "_site/$pg/index.html"
 cp "ar/$pg/index.html" "_site/ar/$pg/index.html"
done
mkdir -p _site/ar
cp ar/index.html _site/ar/index.html

mkdir -p _site/books/covers
for c in books/covers/*.jpg; do cp "$c" _site/books/covers/; done
cp books/catalog.json _site/books/catalog.json
if [ -f books/certificates.json ]; then cp books/certificates.json _site/books/certificates.json; fi

mkdir -p _site/admin _site/ar/admin
cp admin/index.html _site/admin/index.html
cp ar/admin/index.html _site/ar/admin/index.html

mkdir -p _site/assets/css _site/assets/js
cp assets/css/site.css _site/assets/css/site.css
cp assets/js/*.js _site/assets/js/

mkdir -p _site/assets/img
cp assets/img/*.jpg _site/assets/img/

mkdir -p _site/hisn-al-muslim/privacy
cp hisn-privacy.html _site/hisn-al-muslim/privacy/index.html
for d in talha maestro salon-wa lili; do
 mkdir -p "_site/demo/$d"
 cp "demo/$d/index.html" "_site/demo/$d/index.html"
done
mkdir -p _site/work/hikayat-fawakih
cp work/hikayat-fawakih/index.html _site/work/hikayat-fawakih/index.html

mkdir -p _site/r _site/ref _site/ref/terms _site/admin/referrals
cp r/index.html _site/r/index.html
cp ref/index.html _site/ref/index.html
cp ref/terms/index.html _site/ref/terms/index.html
cp admin/referrals/index.html _site/admin/referrals/index.html

cat galpart?.txt | base64 -d | tar xz -C _site

echo "built _site: $(find _site -type f | wc -l) files"
