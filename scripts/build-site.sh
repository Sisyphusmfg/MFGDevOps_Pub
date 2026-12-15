#!/usr/bin/env bash
# Assemble dist/ for the sisyphusdev.com Worker (SDEV-D-04).
# Each domain keeps its own web files; this script mounts them at their paths.
# Run from the repo root: bash scripts/build-site.sh
set -euo pipefail

cd "$(dirname "$0")/.."
rm -rf dist
mkdir -p dist

# Home page and app directory -> /
cp -R Workstreams/Sisyphusdev_Site/site/public/. dist/

# Apps: "<source folder>:<path on the site>"
apps=(
  "Workstreams/POSIWID_Analysis/app:posiwid"
  "Workstreams/POSIWID_Analysis/design-app:design"
  "Workstreams/Goal_Agent/app:goals"
)

for entry in "${apps[@]}"; do
  src="${entry%%:*}"
  dest="dist/${entry##*:}"
  if [ ! -f "$src/index.html" ]; then
    echo "build-site: missing $src/index.html" >&2
    exit 1
  fi
  mkdir -p "$dest"
  cp -R "$src/." "$dest/"
done

# Blog -> /blog/ (BLOG-D-02): one page per published post in Workstreams/Blog/posts/
node scripts/build-blog.mjs Workstreams/Blog/posts dist/blog

# Homepage cards from apps.json (MPUB-D-04). The list in the HTML matches the file.
node scripts/build-home.mjs dist

# /llms.txt from apps.json and the built pages (MPUB-D-05).
node scripts/build-llms.mjs dist

# Sitemaps, markdown alternates, canonical links and JSON-LD (MPUB-D-30).
node scripts/build-discovery.mjs dist

echo "build-site: $(find dist -type f | wc -l | tr -d ' ') files in dist/"
