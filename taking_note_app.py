notes_files = "notes.txt"
file = open(notes_files, "a")
file.close()

def load_notes():
    notes = []
    file = open(notes_files, "r")
    for line in file:
        line = line.strip()
        if ":" in line:
            split_note = line.split(":", 1)
            title = split_note[0].strip()
            content = split_note[1].strip()
            notes.append([title, content])

    file.close()

    return notes


def save_notes(notes):
    file = open(notes_files, "w")
    for note in notes:
        file.write(f"{note[0]}: {note[1]}\n")

    file.close()


def is_digit(text):
    numbers = "0123456789"
    for number in text:
        if number not in numbers:
            return False

    return True


def valid_choice(user_input):
    if not is_digit(user_input):
        return False

    number = int(user_input)
    if 1 <= number <= 5:
        return True
    return False


def all_notes():
    if len(notes) > 0:
        for index in range(len(notes)):
            print(f"\n{index + 1}. {notes[index][0]}")
            print(f"   {notes[index][1]}")
    else:
        print("There are no notes yet.")
print(f"{' Note Taking App ':=^50}\n")

list_process = [
    ["1", "Create new notes"],
    ["2", "Update notes"],
    ["3", "Delete notes"],
    ["4", "View notes"],
    ["5", "Quit"],
]

notes = load_notes()

while True:
    for process in list_process:
        print(f"{process[0]}. {process[1]}")
    print()
    choose = input("Enter number action: ")
    if choose == "":
        print("Input cannot be empty!")
        continue
    if not valid_choice(choose):
        print("Number 1 to 5 only")
        continue
    choose = int(choose)
    print(f"\nChoice: {list_process[choose - 1][1]}\n")

    if choose == 1:
        new_header = input("Enter your note's Title: ").title()
        new_notes = input("Enter your notes: ").capitalize()
        notes.append([new_header, new_notes])
        save_notes(notes)
        print("Note saved!")
        print(f"\n{'-' * 70}")

    elif choose == 2:
        all_notes()
        selected_note = input("Select notes number: ")
        if not is_digit(selected_note):
            print("Invalid choice!")
            continue
        selected_note = int(selected_note)

        if 1 <= selected_note <= len(notes):
            print("\nWhat do you want to update:")
            print("1. Update title")
            print("2. Update note")
            print("3. Cancel")
            update_choice = input("Enter choice [1-3]: ")

            if update_choice == "1":
                update_title = input("Enter new title: ")
                notes[selected_note - 1][0] = update_title

            elif update_choice == "2":
                update_note = input("Enter new note: ")
                notes[selected_note - 1][1] = update_note
            else:
                continue
            save_notes(notes)
            print("Note Updated!")
        else:
            print("Selected note does not exist.")
        print(f"\n{'-' * 70}")

    elif choose == 3:
        all_notes()
        delete_notes = input("Select note number to remove: ")
        if not is_digit(delete_notes):
            print("Invalid choice!")
            continue
        delete_notes = int(delete_notes)
        if 1 <= delete_notes <= len(notes):
            del notes[delete_notes - 1]
            save_notes(notes)
            print("Note Successfully Deleted!")
        else:
            print("No note exists with that index.")
        print(f"\n{'-' * 70}")

    elif choose == 4:
        all_notes()
        print(f"\n{'-' * 70}")
    elif choose == 5:
        print("Exiting app...")
        print("All notes saved!")

        break