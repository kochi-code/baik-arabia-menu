"""
migrate_to_firebase.py
─────────────────────
One-time script to upload menu_data.json into Firebase Firestore.

Usage:
  1. Download your Firebase service account key JSON from:
     Firebase Console → Project Settings → Service Accounts → Generate New Private Key
  2. Save it as 'serviceAccountKey.json' in this directory
  3. Run:  python3 migrate_to_firebase.py
"""

import json
import re
import os

try:
    import firebase_admin
    from firebase_admin import credentials, firestore
except ImportError:
    print("Firebase Admin SDK not installed. Run:")
    print("  pip install firebase-admin")
    exit(1)

# ─── Config ───
SERVICE_ACCOUNT_KEY = 'serviceAccountKey.json'
MENU_DATA_FILE = 'menu_data.json'
COLLECTION_NAME = 'menu_items'

def slugify(text):
    text = re.sub(r'\(.*?\)', '', str(text))
    text = text.strip().lower()
    text = re.sub(r'[^a-z0-9\s-]', '', text)
    text = re.sub(r'\s+', '-', text)
    return text.rstrip('-')

def main():
    # Check for service account key
    if not os.path.exists(SERVICE_ACCOUNT_KEY):
        print(f"ERROR: '{SERVICE_ACCOUNT_KEY}' not found.")
        print("Download it from Firebase Console → Project Settings → Service Accounts → Generate New Private Key")
        return

    # Init Firebase Admin
    cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
    firebase_admin.initialize_app(cred)
    db = firestore.client()

    # Load menu data
    with open(MENU_DATA_FILE, 'r') as f:
        records = json.load(f)

    print(f"Found {len(records)} items in {MENU_DATA_FILE}")

    # Generate unique slugs
    used_slugs = set()
    items = []
    for i, r in enumerate(records):
        slug = slugify(r['Item'])
        if slug in used_slugs:
            slug = f"{slug}-{slugify(r['Category'])}"
        used_slugs.add(slug)

        item = {
            'name': re.sub(r'\s*\(.*?\)', '', str(r['Item'])),
            'fullName': r['Item'],
            'category': r['Category'],
            'price': str(r.get('Price (INR)', '')),
            'available': True,
            'signature': str(r.get('Signature/Custom', '')).strip().lower() == 'yes',
            'slug': slug,
            'order': i
        }
        items.append(item)

    # Upload to Firestore in batches of 500
    batch_size = 500
    total = len(items)
    uploaded = 0

    for start in range(0, total, batch_size):
        batch = db.batch()
        chunk = items[start:start + batch_size]

        for item in chunk:
            doc_ref = db.collection(COLLECTION_NAME).document()
            batch.set(doc_ref, item)

        batch.commit()
        uploaded += len(chunk)
        print(f"Uploaded {uploaded}/{total} items...")

    print(f"\n✅ Successfully uploaded {total} items to Firestore collection '{COLLECTION_NAME}'")
    print(f"\nFirestore security rules (copy to Firebase Console → Firestore → Rules):")
    print("""
rules_version = '2';
service cloud.firestore {
  match /databases/{database}/documents {
    match /menu_items/{itemId} {
      allow read: if true;                    // Anyone can read the menu
      allow write: if request.auth != null;   // Only authenticated users can write
    }
  }
}
""")

if __name__ == '__main__':
    main()
