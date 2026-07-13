'''ingredients = ("Eggs", "Milks", "Apple")
for ingredient in ingredients:
    print(ingredient)'''
#utilisation de enumerate
'''ingredients = ("Eggs", "Milks", "Apple")
for index, ingredient in enumerate(ingredients):
    print(f"{index}: {ingredient}")'''
#utilisation de enumerate avec choix du chiffre de début
'''ingredients = ("Eggs", "Milks", "Apple")
for index, ingredient in enumerate(ingredients, start=1):
    print(f"{index} : {ingredient}")'''
#afficher uniquement les nombres divisibles par 3
'''for i in range(20):
    if i % 3 != 0:
        continue 
    print(i) #afficher uniquement les nombres divisibles par 3'''

ingredients = ("Eggs", "Milks", "Apple")
out_of_stock = ("Watter, Milks")
for ingredient in ingredients:
    if ingredient in out_of_stock:
        print(f"{ingredient} is out of stock")
        break
else:
    print("All ingredients are available")