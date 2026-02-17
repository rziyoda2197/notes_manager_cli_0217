FILE = "notes.txt"

def add_note():
    text = input("Note: ")
    with open(FILE, "a") as f:
        f.write(text + "\n")

def show_notes():
    try:
        with open(FILE) as f:
            print(f.read())
    except:
        print("Note yo'q")

while True:
    print("1.Add 2.Show 0.Exit")
    c = input("> ")

    if c == "1":
        add_note()
    elif c == "2":
        show_notes()
    else:
        break
