from app.database import SessionLocal
from app.models.user import User
from app.models.role import Role
from app.models.user_role import UserRole
from app.utils.hashing import hash_password


def create_super_admin():
    db = SessionLocal()

    admin_email = "admin@gmail.com"
    admin_password = "admin123"
    admin_name = "Super Admin"

    # Check if admin already exists
    existing_admin = db.query(User).filter(
        User.email == admin_email
    ).first()

    if existing_admin:
        print("Super Admin already exists")
        db.close()
        return

    # Create admin user
    new_admin = User(
        full_name=admin_name,
        username="superadmin",
        email=admin_email,
        password=hash_password(admin_password),
        is_active=True,
        is_verified=True
    )

    db.add(new_admin)
    db.commit()
    db.refresh(new_admin)

    # Find Admin role
    admin_role = db.query(Role).filter(
        Role.name == "Admin"
    ).first()

    if not admin_role:
        print("Admin role not found. Run RBAC seed first.")
        db.close()
        return

    # Assign Admin role
    user_role = UserRole(
        user_id=new_admin.id,
        role_id=admin_role.id
    )

    db.add(user_role)
    db.commit()
    db.close()

    print("Super Admin created successfully")


if __name__ == "__main__":
    create_super_admin()