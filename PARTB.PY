# Part C: Mandatory (MAC) and Attribute-Based Access Control (ABAC)
clearance_levels = {
    "Public": 1,
    "Confidential": 2,
    "Restricted": 3,
}

resource_classifications = {
    "course_syllabus.pdf": "Public",
    "grades.txt": "Confidential",
    "admin_records.db": "Restricted",
    "exam_document.pdf": "Restricted",
}

user_clearances = {
    "Bob": "Public",
    "Alice": "Confidential",
    "Charlie": "Restricted",
}


def check_mac_access(user: str, resource: str) -> bool:
    """Grant access only if user clearance is >= resource classification."""
    user_level = clearance_levels.get(user_clearances.get(user, ""))
    res_level = clearance_levels.get(resource_classifications.get(resource, ""))
    if user_level is None or res_level is None:
        return False
    return user_level >= res_level


print("\n--- MAC Tests ---")
print(f"Bob -> course_syllabus.pdf (Public): {check_mac_access('Bob', 'course_syllabus.pdf')}")
print(f"Bob -> grades.txt (Confidential): {check_mac_access('Bob', 'grades.txt')}")
print(f"Alice -> grades.txt (Confidential): {check_mac_access('Alice', 'grades.txt')}")
print(f"Charlie -> exam_document.pdf (Restricted): {check_mac_access('Charlie', 'exam_document.pdf')}")


user_attributes = {
    "Alice": {"role": "Teacher", "department": "Computer Science"},
    "David": {"role": "Teacher", "department": "Biology"},
    "Bob": {"role": "Student", "department": "Computer Science"},
    "Charlie": {"role": "Administrator", "department": "Administration"},
}


def check_abac_exam_access(user: str, resource: str, access_hour: int) -> bool:
    """
    Allow access to exam_document only for a Teacher in Computer Science
    during permitted hours (8 to 17 inclusive, i.e., 08:00 - 17:59).
    """
    if resource != "exam_document":
        return False

    attrs = user_attributes.get(user)
    if attrs is None:
        return False

    is_cs_teacher = (
        attrs.get("role") == "Teacher"
        and attrs.get("department") == "Computer Science"
    )
    in_permitted_time = 8 <= access_hour <= 17
    return is_cs_teacher and in_permitted_time



resource_to_permission = {
    "exam_document": "edit_grades",
    "grades.txt": "view_grades",
}


def compare_rbac_abac(user: str, resource: str, access_hour: int) -> None:
    """Compare RBAC and ABAC access decisions for the same scenario."""
    perm = resource_to_permission.get(resource, "view_courses")
    rbac_decision = check_rbac_access(user, perm)
    abac_decision = check_abac_exam_access(user, resource, access_hour)

    print(
        f"User={user}, Resource={resource}, Hour={access_hour:02d}:00 | "
        f"RBAC={rbac_decision} | ABAC={abac_decision}"
    )


print("\n--- RBAC vs ABAC Comparison ---")
# Test Case 1: CS Teacher during permitted hours (10:00)
compare_rbac_abac("Alice", "exam_document", 10)

# Test Case 2: CS Teacher outside permitted hours (22:00)
compare_rbac_abac("Alice", "exam_document", 22)

# Test Case 3: Non-CS Teacher during permitted hours (11:00)
compare_rbac_abac("David", "exam_document", 11)