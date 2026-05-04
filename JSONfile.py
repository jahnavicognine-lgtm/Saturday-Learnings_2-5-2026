import json

data = {
    "name": "Jahnavi",
    "age": 22,
    "skills": ["Python", "ML"]
}

# Writing JSON
with open("data.json", "w") as f:
    json.dump(data, f)

# Reading JSON
with open("data.json", "r") as f:
    loaded_data = json.load(f)
    print(loaded_data)