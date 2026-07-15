import json
import re
import os
import difflib

def slugify(text):
    text = re.sub(r'\(.*?\)', '', str(text))
    text = text.strip().lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text

with open('menu_data.json', 'r') as f:
    records = json.load(f)

slugs = []
used_slugs = set()
for r in records:
    base_slug = slugify(r['Item'])
    if base_slug in used_slugs:
        base_slug = f"{base_slug}-{slugify(r['Category'])}"
    used_slugs.add(base_slug)
    slugs.append(base_slug)

files = os.listdir('assets/menu')
for file in files:
    if file == '.DS_Store': continue
    name, ext = file.rsplit('.', 1)
    if name not in slugs:
        matches = difflib.get_close_matches(name, slugs, n=1, cutoff=0.5)
        if matches:
            best_match = matches[0]
            old_path = os.path.join('assets/menu', file)
            new_path = os.path.join('assets/menu', f"{best_match}.{ext}")
            print(f"Renaming {file} -> {best_match}.{ext}")
            os.rename(old_path, new_path)
        else:
            print(f"Could not find match for {file}")
