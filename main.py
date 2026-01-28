# Demander une phrase
phrase = input("Veuillez entrer une phrase : ")
# supprimer les espaces inutiles au début et à la fin
phrase = phrase.strip()
# Compter le nombre de mots dans la phrase
mots = phrase.split()
nombre_de_mots = len(mots)
print("Le nombre de mots dans la phrase est :", nombre_de_mots)

# trouver le mot le plus long
mot_long = mots[0]
for mot in mots:
    if len(mot) > len(mot_long):
        mot_long = mot
print("Le mot le plus long est :", mot_long)
# verifier si la phrase est un palindrome
phrase_sans_espaces = phrase.replace(" ", "").lower()
if phrase_sans_espaces == phrase_sans_espaces[::-1]:
    print("La phrase est un palindrome.")
else:
    print("La phrase n'est pas un palindrome.")
    