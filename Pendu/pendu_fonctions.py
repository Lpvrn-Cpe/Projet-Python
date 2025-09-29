#----------------------------------------------------------------------------#
# Auteur : Loup Viornery                                                     #
# Date : 29/09/2025                                                          #
# But : Pendu sur console puis sur interface graphique en utilisant tkinter  #
# ToDo :                                                                     #
#----------------------------------------------------------------------------#


# Version 1
# Fonctions du jeu du Pendu 
import random
import os

# Charger les mots depuis un fichier (toujours relatif au dossier du script)
def charger_mots(nom_fichier="mots.txt"):
    base_dir = os.path.dirname(__file__)   # dossier du script
    chemin = os.path.join(base_dir, nom_fichier)
    with open(chemin, "r", encoding="utf-8") as f:
        return [m.strip().lower() for m in f]

# Choisir un mot aléatoire
def choisir_mot(mots):
    return random.choice(mots)

# Afficher le mot avec les lettres devinées
def afficher_mot(mot, devinees):
    return " ".join([c if c in devinees else "_" for c in mot])

# Vérifier si le mot est entièrement trouvé
def mot_trouve(mot, devinees):
    return all(c in devinees for c in mot)

# Programme principal du jeu (modifié en version 2)
def jouer_pendu(mots):
    mot = choisir_mot(mots)
    devinees = {mot[0]}
    essais = 8

    print("\n=== Nouvelle partie du Pendu ===")
    print("Mot à deviner :", afficher_mot(mot, devinees))

    while essais > 0 and not mot_trouve(mot, devinees):
        lettre = input("Propose une lettre : ").lower()

        # ===== Version 2 : avertir si la lettre a déjà été donnée =====
        if lettre in devinees:
            print("Tu as déjà donné cette lettre !")
            continue

        if lettre in mot:
            devinees.add(lettre)
            print("Bien !")
        else:
            essais -= 1
            print("Raté ! Il reste", essais, "essais.")

        print("Mot :", afficher_mot(mot, devinees))

    if mot_trouve(mot, devinees):
        print("Bravo ! Le mot était :", mot)
        # Version 2 : retourner le score (nb d'essais restants) 
        return essais
    else:
        print("Perdu ! Le mot était :", mot)
        # Version 2 : score nul en cas de défaite
        return 0
