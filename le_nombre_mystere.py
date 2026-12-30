nb_myster=37
compteur=1
nombre = int ( input(" saisir un nombre :"))
while nombre != nb_myster :
    if nombre > nb_myster :
        print("trop grand")
    elif nombre < nb_myster :
        print("trop petite") 
    nombre = int ( input(" saisir un nombre :"))
    compteur+=1

print(f"bravo,trouve en {compteur} essais") 
          
      