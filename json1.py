import json

data = {
    "name": "Liyana",
    "course": "BTech IT"
}

with open("data.json", "w") as file:
    json.dump(data, file)

with open("data.json", "r") as file:
    content = json.load(file)

print(content)