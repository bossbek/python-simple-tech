#Exercice
nbr_1 = float(input("Entrez votre premier nombre décimal "))
nbr_2 = float(input("Entrez votre second nombre décimal "))
user_symb = input("entrez un symbole entre ces deux (+ ou -)")
if user_symb == "+":
    sum_result = nbr_1 + nbr_2
    print(f"la somme de votre opération est {sum_result}")
elif user_symb == "-":
    diff_result = nbr_1 - nbr_2
    print(f"la différence de votre opération est {diff_result}")
else:
    print("l'opération demandée n'est pas supportée")