# Part B: Role-Based Access Control (RBAC)

# 1. Define roles and their assigned permissions
roles_permissions = {
    "Student": {"view_courses", "submit_assignment", "view_grades"},
    "Teacher": {"view_courses", "view_grades", "edit_grades"},
    "Administrator": {"view_courses", "view_grades", "edit_grades", "manage_users"},
}

# 2. Assign roles to fictitious users
users_roles = {
    "Alice": "Teacher",
    "Bob": "Student",
    "Charlie": "Administrator",
}


def check_rbac_access(user: str, permission: str) -> bool:
    """Return True if the user's assigned role includes the requested permission."""
    role = users_roles.get(user)
    if role is None:
        return False
    return permission in roles_permissions.get(role, set())


# 3. Test cases
print("--- RBAC Tests ---")
bob_can_edit = check_rbac_access("Bob", "edit_grades")
alice_can_view = check_rbac_access("Alice", "view_grades")

print(f"Can Bob (Student) edit grades? {bob_can_edit}")
print(f"Can Alice (Teacher) view grades? {alice_can_view}")