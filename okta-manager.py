import requests

OKTA_DOMAIN = "https://trial-2674011.okta.com"
API_TOKEN = "FMf2NP_71VfRtTedRKHuN-G8S_K8IDnV7iFKLiB0pX7gwair-uTlq78ROD8bnAPP"
HEADERS = {
    "Authorization": f" {API_TOKEN}",
    "Content-Type": "application/json"
}

def get_group_id(group_name):
    url = f"{OKTA_DOMAIN}/api/v1/groups?q={group_name}"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    groups = res.json()
    return groups[0]["id"]

def get_all_users():
    url = f"{OKTA_DOMAIN}/api/v1/users"
    res = requests.get(url, headers=HEADERS)
    res.raise_for_status()
    return res.json()
#a function that adds users to a group
def add_users(group_id):
    users = get_all_users()
    for user in users:
        user_id = user["id"]
        url = f"{OKTA_DOMAIN}/api/v1/groups/{group_id}/users/{user_id}"
        requests.put(url, headers=HEADERS)
#a function that removes users from a group
def remove_users(group_id):
    users = get_all_users()
    #Loops through each user and removes them from the group
    for user in users:
        user_id = user["id"]
        url = f"{OKTA_DOMAIN}/api/v1/groups/{group_id}/users/{user_id}"
        requests.delete(url, headers=HEADERS)

if __name__ == "__main__":
    group_name = "Remediation"
    group_id = get_group_id(group_name)
    print("1. Add all users to group")
    print("2. Remove all users from group")
    choice = input("Enter choice: ")
    if choice == "1":
        add_users(group_id)
        print(f"All users added to group {group_name}")
    elif choice == "2":
        remove_users(group_id)
        print(f"All users removed from group {group_name}")
    else:
        print("Invalid choice")