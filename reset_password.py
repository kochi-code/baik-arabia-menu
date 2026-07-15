"""
Reset the password for the admin user.
"""
import os, sys

try:
    import firebase_admin
    from firebase_admin import credentials, auth
except ImportError:
    print("Run: pip install firebase-admin")
    exit(1)

SERVICE_ACCOUNT_KEY = 'baik-arabia-menu-firebase-adminsdk-fbsvc-a945633da9.json'

cred = credentials.Certificate(SERVICE_ACCOUNT_KEY)
firebase_admin.initialize_app(cred)

EMAIL = 'baikarabia2024@gmail.com'

try:
    user = auth.get_user_by_email(EMAIL)
    print(f"Found user: {EMAIL} (UID: {user.uid})")
    
    new_password = input("Enter new password (min 6 chars): ").strip()
    if len(new_password) < 6:
        print("Password must be at least 6 characters.")
        exit(1)
    
    auth.update_user(user.uid, password=new_password)
    print(f"\n✅ Password updated for {EMAIL}")
    print(f"   New password: {new_password}")
    print("\nYou can now log in with this password.")
except auth.UserNotFoundError:
    print(f"❌ User '{EMAIL}' not found in Firebase Auth.")
    print("Creating new user...")
    new_password = input("Enter password (min 6 chars): ").strip()
    if len(new_password) < 6:
        print("Password must be at least 6 characters.")
        exit(1)
    user = auth.create_user(email=EMAIL, password=new_password)
    print(f"\n✅ Created user {EMAIL} (UID: {user.uid})")
