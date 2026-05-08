harish = open(r"C:\Users\haris\Desktop\AI\1. Python for AI\harry.txt", "w")
print("work done")

with open(r"C:\Users\haris\Desktop\AI\1. Python for AI\harry.txt", "a") as f:
    f.write("i am back")

with open(r"C:\Users\haris\Desktop\AI\1. Python for AI\harry.txt", "r") as f:
    content = f.read()
    print(type(content))
    print(content)

import json

data = {
    "name": "Harry",
    "role": "AI Engineer"
}

with open("user.json", "w") as file:
    json.dump(data, file)

with open("user.json", "r") as file:
    content = json.load(file)
    print(content)

