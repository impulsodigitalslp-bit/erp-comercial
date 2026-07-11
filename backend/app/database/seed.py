from app.core.security import hash_password

# ...

admin = User(
    username="admin",
    full_name="Administrador",
    email="admin@impulsoerp.local",
    password_hash=hash_password("admin123"),
    is_active=True
)