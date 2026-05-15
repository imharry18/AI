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
        print("Enter the file name: ")
        fileName = input()
        with open(fileName+".txt", "r") as file:
            print(file.read())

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
