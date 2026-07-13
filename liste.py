#générer une liste hétérogène
liste_hétérogène = [1, 2, 24,78, "bek", "Ikram", [4, 3, 2]]


print(liste_hétérogène[6][1]) #accéder à l'élément d'un élément
liste_hétérogène.append(450) #ajouter un élément à la fin d'une liste
liste_hétérogène.insert(2, 33.33) #inserer "33,33" à l'index 2
del liste_hétérogène[1] #supprimer l'élément à l'index 1
element_deleted = liste_hétérogène.pop() #supprimer le dernier élement et le retourne
element_one = liste_hétérogène.pop(1) #supprimer le premier élément et le retourner
last_element = liste_hétérogène[-1] #retounrne le dernier élément d'une liste
second_last_element = liste_hétérogène[-2] #retourne l'avant dernier élément
number_of_element = len(liste_hétérogène) #afficher la taille de notre liste

print(liste_hétérogène)
print(last_element, second_last_element)

#additionner deux listes
liste_1 = [1, 2, 3]
liste_2 = [3, 4, 5]
full_list = liste_1 + liste_2
print(full_list)

#étendre une liste
liste_3 =[6, 7, 8]
full_list.extend(liste_3)
print(full_list)