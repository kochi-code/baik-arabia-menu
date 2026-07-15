import json
import os
import re

def slugify(text):
    text = re.sub(r'\(.*?\)', '', str(text))
    text = text.strip().lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text

with open('menu_data.json', 'r') as f:
    records = json.load(f)

used_slugs = set()
for r in records:
    base_slug = slugify(r['Item'])
    if base_slug in used_slugs:
        base_slug = f"{base_slug}-{slugify(r['Category'])}"
    used_slugs.add(base_slug)
    r['slug'] = base_slug

print("Missing items:")
for r in records:
    if r['Category'] in ['Juice', 'Desserts & Faloodas']:
        if not os.path.exists(f"assets/menu/{r['slug']}.png") and not os.path.exists(f"assets/menu/{r['slug']}.jpg"):
            print(f"{r['slug']}|{r['Imagen Prompt']}")
