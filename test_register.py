import os
import sys

# Add backend to path
sys.path.insert(0, os.path.abspath('backend'))

from app import create_app
from extensions import db
from services.auth_service import AuthService

app = create_app()

with app.app_context():
    print("Testing registration...")
    try:
        import uuid
        email = f"test_{uuid.uuid4()}@example.com"
        result = AuthService.register(
            full_name="Test User",
            email=email,
            password="Password123!",
            preferred_currency="USD",
        )
        print("Registration successful:", result)
    except Exception as e:
        print("Registration failed:", e)
        import traceback; traceback.print_exc()
