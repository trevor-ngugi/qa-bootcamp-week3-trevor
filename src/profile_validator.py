
people=[
    {"id": 1, "username": "John", "settings":{"notifications":True}},
    {"id": 2, "username": "Jane"},
    {"id": 3, "username": "Bob", "settings":{"notifications":False}},
    {}
]

def isNotified(user):
    return user.get("settings", {}).get("notifications", False)

print(isNotified(people[0]))  # True
print(isNotified(people[1]))  # False
print(isNotified(people[2]))  # False
print(isNotified(people[3]))  # False
print(people[3].get("settings"))
