import json
with open("practice5/config/project.json", "r", encoding="utf-8") as file:
    project = json.load(file)
print("Название проекта:", project["name"])
print("Версия:", project["version"])
print("Количество возможностей:", len(project["features"]))