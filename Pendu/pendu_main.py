#----------------------------------------------------------------------------#
# Auteur : Loup Viornery                                                     #
# Date : 29/09/2025                                                          #
# But : Pendu sur console puis sur interface graphique en utilisant tkinter  #
# ToDo :                                                                     #
#----------------------------------------------------------------------------#

# Version 1 & 2
# Programme principal du Pendu
from pendu_fonctions import charger_mots, jouer_pendu

# Charger les mots
mots = charger_mots("mots.txt")

# Version 2 : garder le meilleur score 
meilleur_score = 0

#  Version 2 : boucle principale avec possibilité de rejouer
while True:
    score = jouer_pendu(mots)

    if score > meilleur_score:
        meilleur_score = score
        print("🎉 Nouveau meilleur score :", meilleur_score)
    else:
        print("Meilleur score actuel :", meilleur_score)

    rejouer = input("\nVeux-tu rejouer ? (o/n) : ").lower()
    if rejouer != "o":
        print("Merci d'avoir joué ! Ton meilleur score est :", meilleur_score)
        break
