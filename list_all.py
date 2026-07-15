import json
with open('menu_data.json', 'r') as f:
    records = json.load(f)
for r in records:
    print(r['Item'])
