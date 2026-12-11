
# 1. Import required modules
# 2. Set the file name
# 3. Read saved titles
# 4. Check duplicate IDs and save new titles
# 5. Fetch post data from API
# 6. Show saved titles
# 7. Create the main menu
# 8. Run the main function

import requests
import os

file_name = "titles.txt"


def read(fil_name):
    if not os.path.exists(fil_name):
        return ""

    with open(fil_name, "r", encoding="utf-8") as file:
        return file.read()


def save_file(fil_name, row):
    data = read(fil_name)

    post_id = []

    for line in data.splitlines():
        old_id = line.split("-")[0].strip()
        post_id.append(old_id)

    new_id = row.split("-")[0].strip()

    if new_id in post_id:
        print("Post ID already exists!")

    else:
        with open(fil_name, "a", encoding="utf-8") as file:
            file.write(row)

        print("Post saved successfully!")


def save_post():
    while True:
        try:
            post_num = int(input("Enter post number (1-100): "))

            if post_num < 1 or post_num > 100:
                print("Number must be between 1 and 100.")
                continue

            break

        except ValueError:
            print("Please enter a valid number!")

    try:
        request = requests.get(
            f"https://jsonplaceholder.typicode.com/posts/{post_num}",
            timeout=10
        )

        request.raise_for_status()

        data = request.json()

        post_id = data["id"]
        post_title = data["title"]

        print("Post ID:", post_id)
        print("Post Title:", post_title)

        rows = f"{post_id} - {post_title}\n"

    except requests.exceptions.RequestException as e:
        print(f"Error: {e}")
        return

    save_file(file_name, rows)


def show_file():
    data = read(file_name)

    if not data:
        print("No saved titles")
        return

    print(data)


def main():
    while True:
        print("""
1. Fetch and Save a Post Title
2. Show Saved Titles
3. Exit
""")

        user = input("Enter your choice: ")

        if user == "1":
            save_post()

        elif user == "2":
            show_file()

        elif user == "3":
            print("Program closed.")
            break

        else:
            print("Invalid choice! Please try again.")


if __name__ == "__main__":
    main()
