from backend.core.database import SessionLocal
from backend.crud.user_crud import create_user, get_user_by_email
from backend.schemas.scan import UserCreate

db = SessionLocal()
email = "test@example.com"
existing_user = get_user_by_email(db, email)
if existing_user:
    print(f"User '{email}' already exists!")
else:
    user_in = UserCreate(
        username="testuser",
        email=email,
        password="password123",
        role="user"
    )
    user = create_user(db, user_in)
    print(f"User '{email}' created successfully with password: 'password123'")
db.close()
