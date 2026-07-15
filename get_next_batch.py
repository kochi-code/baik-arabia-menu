import json
import re
import os

def slugify(text):
    text = re.sub(r'\(.*?\)', '', text)  # remove parenthetical
    text = text.strip().lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text

with open('menu_data.json', 'r') as f:
    records = json.load(f)

# Track used slugs to disambiguate
used_slugs = set()
for r in records:
    base_slug = slugify(r['Item'])
    if base_slug in used_slugs:
        base_slug = f"{base_slug}-{slugify(r['Category'])}"
    used_slugs.add(base_slug)
    r['slug'] = base_slug

# Find remaining
batch = []
for r in records:
    img_path = f"assets/menu/{r['slug']}.webp"
    # we need to check if .jpg or .png or .webp exists since generate_image outputs image, we assume webp or png. The prompt says 'chicken-mandi.jpg', but the tool saves as what? The tool saves as an artifact, wait! The generate_image tool saves the image as an artifact, and we can move it to assets/menu.
    
