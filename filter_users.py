import json

def filter_users_by_name(name):
    """Filter users by name."""
    try:
        with open("users.json", "r") as file:
            users = json.load(file)
    except FileNotFoundError:
        print("File not found.")

    filtered_users = [user for user in users if user["name"].lower() == name.lower()]

    if not filtered_users:
        print("No users found with this name.")

    for user in filtered_users:
        print(user)



def filter_users_by_age(age):
    """Filter users by age."""
    try:
        with open("users.json", "r") as file:
            users = json.load(file)
    except FileNotFoundError:
        print("File not found.")

    filtered_users = [user for user in users if user["age"] == age]

    if not filtered_users:
        print("No users found for this age.")

    for user in filtered_users:
        print(user)


def filter_users_by_email(email):
    """Filter users by email."""
    try:
        with open("users.json", "r") as file:
            users = json.load(file)
    except FileNotFoundError:
        print("File not found.")

    filtered_users = [user for user in users if user["email"] == email]

    if not filtered_users:
        print("No users found for this email address.")

    for user in filtered_users:
        print(user)



def main():
    num_of_times = int(input("How many times would you like to filter? "))

    while(num_of_times > 0):
        filter_option = input("What would you like to filter by? ('name' , 'age' or 'email'): ").strip().lower()

        if filter_option == "name":
            name_to_search = input("Enter a name to filter users: ").strip()
            filter_users_by_name(name_to_search)

        elif filter_option == "age":
            age_to_search = int(input("Enter an age to filter users: "))
            filter_users_by_age(age_to_search)

        elif filter_option == "email":
            email_to_search = input("Enter email to filter users: ")
            filter_users_by_email(email_to_search)

        else:
            print("Filtering by that option is not yet supported.")

        num_of_times -= 1


if __name__ == "__main__":
    main()