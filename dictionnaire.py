#créer un dictionnaire vide
recipe = {
    "name": "apple pie",
    "time": "2H",
    "ingredients": ["apple", "pie crust"],
    "steps": { #un dictionnaire dans un dictionnaire
        "preparation": ["cut the apple", "put them on pie crust"],
        "cooking": ["Bake for 2h"]
    }
}
print(recipe)
print(recipe["name"]) #accéder à la clé d'un dictionnaire
print(recipe["steps"]["preparation"]) #accéder à un élément d'un élément