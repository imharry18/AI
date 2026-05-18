# AI note maker

while(True):
    print("Choose an option:")
    print("1. Add note")
    print("2. View notes")
    print("3. Search Notes")
    print("4. Exit")
    choice = input("Enter your choice: ")

    if(choice=="1"):
        print("Enter the file name: ")
        fileName = input()

        with open(fileName+".txt", "a") as file:
            print("Enter your note: ")
            note = input()
            file.write(note)

            print("Note added successfully")
    elif(choice=="2"):
        import os
        files = [f for f in os.listdir('.') if f.endswith('.txt')]
        
        if not files:
            print("No notes found.")
        else:
            print("Available notes:")
            for f in files:
                print(f"- {f[:-4]}") # Show the name without the .txt extension
            
            print("Enter the file name to view: ")
            fileName = input()
            try:
                with open(fileName+".txt", "r") as file:
                    print("\n--- Note Content ---")
                    print(file.read())
                    print("--------------------\n")
            except FileNotFoundError:
                print("Error: File not found.\n")

    elif(choice=="3"):
        print("Enter the file name: ")
        fileName = input()
        with open(fileName+".txt", "r") as file:
            content = file.read()
            if(fileName in content):
                print("Note found")
            else:
                print("Note not found")
    if(choice == "4"):
        break