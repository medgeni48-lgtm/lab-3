# Exo 3 TOUT
from datetime import datetime

ROLE_PERMISSIONS = {
    "Student": {"view_courses", "submit_assignment", "view_grades"},
    "Teacher": {"view_courses", "view_grades", "edit_grades"},
    "Administrator": {"view_courses", "view_grades", "edit_grades", "manage_users"},
}

users = {}
audit_log = []


def log_event(action: str, detail: str) -> None:
    timestamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    audit_log.append(f"[{timestamp}] {action}: {detail}")


def create_user(user_id: str, name: str, role: str, department: str = "General") -> bool:
    if not user_id or user_id in users:
        print(f"Error: User ID '{user_id}' is empty or already exists.")
        return False
    if role not in ROLE_PERMISSIONS:
        print(f"Error: Invalid role '{role}'.")
        return False

    users[user_id] = {
        "name": name,
        "role": role,
        "department": department,
        "active": True,
    }
    log_event("CREATE_USER", f"id={user_id}, name={name}, role={role}, dept={department}")
    print(f"User '{user_id}' created with role '{role}'.")
    return True


def change_role(user_id: str, new_role: str) -> bool:
    if user_id not in users:
        print(f"Error: Unknown user '{user_id}'.")
        return False
    if new_role not in ROLE_PERMISSIONS:
        print(f"Error: Invalid role '{new_role}'.")
        return False

    old_role = users[user_id]["role"]
    users[user_id]["role"] = new_role
    log_event("CHANGE_ROLE", f"id={user_id}, {old_role} -> {new_role}")
    print(f"User '{user_id}' role changed from '{old_role}' to '{new_role}'.")
    return True


def get_effective_permissions(user_id: str) -> set:
    user = users.get(user_id)
    if not user or not user["active"]:
        return set()
    return ROLE_PERMISSIONS.get(user["role"], set())


def display_permissions(user_id: str) -> None:
    if user_id not in users:
        print(f"Error: Unknown user '{user_id}'.")
        return

    user = users[user_id]
    perms = get_effective_permissions(user_id)
    status = "ACTIVE" if user["active"] else "INACTIVE"
    print(
        f"User '{user_id}' ({user['name']}) | Role: {user['role']} | "
        f"Status: {status} | Effective Permissions: {sorted(perms)}"
    )


def update_user_info(user_id: str, department: str = None, active: bool = None) -> bool:
    if user_id not in users:
        print(f"Error: Unknown user '{user_id}'.")
        return False

    changes = []
    if department is not None and department != "":
        users[user_id]["department"] = department
        changes.append(f"department={department}")
    if active is not None:
        users[user_id]["active"] = active
        changes.append(f"active={active}")

    if changes:
        log_event("UPDATE_INFO", f"id={user_id}, {', '.join(changes)}")
        print(f"Updated '{user_id}': {', '.join(changes)}.")
    return True


def deactivate_user(user_id: str) -> bool:
    if user_id not in users:
        print(f"Error: Unknown user '{user_id}'.")
        return False

    users[user_id]["active"] = False
    log_event("DEACTIVATE_USER", f"id={user_id}, access disabled")
    print(f"Account '{user_id}' deactivated. Effective access is now denied.")
    return True


def display_audit_log() -> None:
    print("\n--- Audit Log ---")
    if not audit_log:
        print("No audit entries recorded yet.")
        return
    for entry in audit_log:
        print(entry)


def run_required_tasks_demo() -> None:
    print("=== Running Required Tasks Demonstration ===")
    create_user("U01", "Alice", "Teacher", "Computer Science")
    create_user("U02", "Bob", "Student", "Computer Science")
    create_user("U03", "Charlie", "Administrator", "IT")
    create_user("U04", "Diana", "Student", "Medicine")

    print("\n-- Permissions for each user --")
    for uid in ("U01", "U02", "U03", "U04"):
        display_permissions(uid)

    print("\n-- Change Bob's role to Teacher --")
    change_role("U02", "Teacher")
    display_permissions("U02")

    print("\n-- Deactivate Bob and check access --")
    deactivate_user("U02")
    display_permissions("U02")

    display_audit_log()


def menu_loop() -> None:
    while True:
        print("\n=== IAM Menu ===")
        print("1. Create a user")
        print("2. Assign or change a role")
        print("3. Display user permissions")
        print("4. Update user information")
        print("5. Deactivate an account")
        print("6. Display audit log")
        print("0. Exit")

        choice = input("Choose an option: ").strip()
        if choice == "1":
            uid = input("User ID: ").strip()
            name = input("Name: ").strip()
            role = input("Role (Student/Teacher/Administrator): ").strip()
            dept = input("Department: ").strip() or "General"
            create_user(uid, name, role, dept)
        elif choice == "2":
            uid = input("User ID: ").strip()
            role = input("New Role (Student/Teacher/Administrator): ").strip()
            change_role(uid, role)
        elif choice == "3":
            uid = input("User ID: ").strip()
            display_permissions(uid)
        elif choice == "4":
            uid = input("User ID: ").strip()
            dept = input("New Department (leave blank to skip): ").strip()
            update_user_info(uid, department=dept if dept else None)
        elif choice == "5":
            uid = input("User ID: ").strip()
            deactivate_user(uid)
        elif choice == "6":
            display_audit_log()
        elif choice == "0":
            print("Exiting IAM application.")
            break
        else:
            print("Invalid menu choice. Please try again.")


if __name__ == "__main__":
    run_required_tasks_demo()
    # Uncomment the line below if you want the interactive menu after the demo:
    # menu_loop()