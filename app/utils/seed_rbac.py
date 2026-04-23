from app.database import SessionLocal
from app.models.role import Role
from app.models.permission import Permission


def seed_roles_permissions():
    db = SessionLocal()

    roles = [
        "Customer",
        "Vendor",
        "Admin",
        "Super Admin"
    ]

    permissions = [
        "create_product",
        "update_product",
        "delete_product",
        "manage_users",
        "assign_roles",
        "view_orders",
        "manage_payments"
    ]

    for role_name in roles:
        existing_role = db.query(Role).filter(
            Role.name == role_name
        ).first()

        if not existing_role:
            db.add(Role(name=role_name))

    for permission_name in permissions:
        existing_permission = db.query(Permission).filter(
            Permission.name == permission_name
        ).first()

        if not existing_permission:
            db.add(Permission(name=permission_name))

    db.commit()
    db.close()

    print("RBAC seeding completed successfully")




if __name__ == "__main__":
 seed_roles_permissions()
