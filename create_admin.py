"""
create_admin.py
───────────────
Creates a new admin user in Firebase Authentication.

Usage:
  python3 create_admin.py
"""

import os

try:
    import firebase_admin
    from firebase_admin import credentials, auth
except ImportError:
    print("Firebase Admin SDK not installed. Run:")
    print("  pip install firebase-admin")
    exit(1)

SERVICE_ACCOUNT_KEY = 'baik-arabia-menu-firebase-adminsdk-fbsvc-a945633da9.json'

def main():
    if not os.path.exists(SERVICE_ACCOUNT_KEY):
        print(f"ERROR: '{SERVICE_ACCOUNT_KEY}' not found.")
        return

    # Init Firebase
    cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
    firebase_admin.initialize_app(cred)

    print("═" * 50)
    print("  CREATE ADMIN USER")
    print("═" * 50)

    email = input("\nEmail (press Enter for admin@baikarabia.com): ").strip()
    if not email:
        email = "admin@baikarabia.com"

    password = input("Password (min 6 characters): ").strip()
    if len(password) < 6:
        print("ERROR: Password must be at least 6 characters.")
        return

    # Check if user already exists
    try:
        existing = auth.get_user_by_email(email)
        print(f"\n⚠️  User '{email}' already exists (UID: {existing.uid})")
        choice = input("Do you want to UPDATE their password instead? (y/n): ").strip().lower()
        if choice == 'y':
            auth.update_user(existing.uid, password=password)
            print(f"\n✅ Password updated for '{email}'")
        else:
            print("Cancelled.")
    except auth.UserNotFoundError:
        user = auth.create_user(email=email, password=password)
        print(f"\n✅ Admin user created!")
        print(f"   Email: {email}")
        print(f"   UID:   {user.uid}")

    print("\nYou can now log into the admin panel with these credentials.")

if __name__ == '__main__':
    main()
