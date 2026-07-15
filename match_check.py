import json
import re
import os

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
unmatched_files = []
for file in files:
    if file == '.DS_Store': continue
    name = file.rsplit('.', 1)[0]
    if name not in slugs:
        unmatched_files.append(file)

print(f"Total slugs: {len(slugs)}")
print(f"Total files: {len(files)}")
print(f"Unmatched files: {unmatched_files}")
