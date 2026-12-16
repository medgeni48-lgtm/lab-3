  #Part A 
users = ["Alice", "Bob", "Charlie"]

# Resource
resources = {
    "grades.txt": {
        "owner": "Alice",
        "permissions": {
            "Alice": ["read", "write"]
        }
    }
}

# Grant permission
def grant_access(owner, filename, user, permission):

    if filename not in resources:
        return False

    if resources[filename]["owner"] != owner:
        return False

    if user not in users or permission not in ["read", "write"]:
        return False

    resources[filename]["permissions"].setdefault(user, [])

    if permission not in resources[filename]["permissions"][user]:
        resources[filename]["permissions"][user].append(permission)

    return True


# Check permission
def check_dac_access(user, filename, permission):

    if filename not in resources:
        return False

    return permission in resources[filename]["permissions"].get(user, [])


# Test
print("Before granting:", check_dac_access("Bob", "grades.txt", "read"))

grant_access("Alice", "grades.txt", "Bob", "read")

print("After granting:", check_dac_access("Bob", "grades.txt", "read"))

