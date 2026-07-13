import random
#générer un nombre aléatoire
number_to_guess = random.randint(1, 1000)
#initialiser le nombre à deviner
guess = -1
abandon = False #pour sortir de la boucle
#Tant que l'utilisateur entre un nombre différent
while guess != number_to_guess:
    #demander à l'utilisateur d'entrer un numero
    instruction = input("Entrez un nombre entre 1 et 1000. (Tapez 'q' pour quitter)")
    if not instruction.isnumeric(): #si instruction n'est pas un nombre
        if instruction == "q" or instruction == "Q":
            abandon = True
            break #arreter le programme et sortir de la boucle
        else:
            print("Entré invalide")
            continue #recommencer la boucle

    guess = int(instruction)
    #vérifier si le nombre est plus grand
    if guess > number_to_guess:
        print("Le nombre est supérieur")
    elif guess < number_to_guess:
        print("le nombre est inférieur")
if abandon == True:
    print(f"Merci d'avoir essayé ! le bon nombre etait {number_to_guess}")
else:
    print(f"Bravo, vous avez devinez le bon nombre {number_to_guess}")