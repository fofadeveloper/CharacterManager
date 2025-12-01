import sys
from character import Character
import storage


def display_menu():
    """Display the main menu of the program."""
    # چاپ منوی اصلی برای کاربر
    print("\n=== Character Manager ===")
    print("1. Add new character")
    print("2. List characters")
    print("3. Exit")


def handle_add():
    """Add a new character using user input."""
    # گرفتن ورودی از کاربر برای ساخت شخصیت جدید
    name = input("Name: ")
    level = int(input("Level: "))
    health = int(input("Health: "))

    # خواندن لیست موجود + اضافه کردن شخصیت جدید
    characters = storage.load_characters()
    new_char = Character(name, level, health)
    characters.append(new_char.to_dict())
    storage.save_characters(characters)

    print("Character added successfully!")


def handle_list():
    """List all saved characters."""
    # نمایش لیست شخصیت ها
    characters = storage.load_characters()

    if not characters:
        print("No characters found.")
        return

    print("\n--- Saved Characters ---")
    for c in characters:
        print(f"Name: {c['name']}, Level: {c['level']}, Health: {c['health']}")


def run():
    """Main program loop."""
    # حلقه اصلی برنامه
    while True:
        display_menu()
        choice = input("Your choice: ")

        if choice == '1':
            handle_add()
        elif choice == '2':
            handle_list()
        elif choice == '3':
            sys.exit()
        else:
            print("Invalid option. Try again.add()")


if __name__ == "__main__":
    run()
