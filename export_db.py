import json
import firebase_admin
from firebase_admin import credentials, firestore
import os

key_path = 'baik-arabia-menu-firebase-adminsdk-fbsvc-a945633da9.json'
if not os.path.exists(key_path):
    print(f"Key not found: {key_path}")
    exit(1)

cred = credentials.Certificate(key_path)
firebase_admin.initialize_app(cred)
db = firestore.client()

docs = db.collection('menu_items').stream()

items = []
for doc in docs:
    d = doc.to_dict()
    d['id'] = doc.id
    items.append(d)

with open('db_dump.json', 'w') as f:
    json.dump(items, f, indent=2)

print(f"Dumped {len(items)} items.")
