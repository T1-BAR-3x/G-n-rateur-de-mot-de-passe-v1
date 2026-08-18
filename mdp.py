import tkinter as tk
import random

#fonction de génération de mdp
def générer_mdp():

    mdp = ""
    caractères = ""
    chiffres = "0123456789"
    minuscules = "azertyuiopqsdfghjklmwxcvbn"
    majuscules = "AZERTYUIOPQSDFGHJKLMWXCVBN"
    spéciaux = "@][{}/:.;?*+&-"
    #caractères = "123456789azertyuiopqsdfghjklmwxcvbnAZERTYUIOPQSDFGHJKLMWXCVBN@][{}/:.;?*+&-"

    if chiffres_is_true.get():
        caractères += chiffres
    if minuscules_is_true.get():
        caractères += minuscules
    if majuscules_is_true.get():
        caractères += majuscules
    if spéciaux_is_true.get():
        caractères += spéciaux
    if not chiffres_is_true.get()and not minuscules_is_true.get()and not majuscules_is_true.get()and not spéciaux_is_true.get():
        label.config(text="Veuillez cocher au moins une case")
        fenetre.geometry(""+str(len("Veuillez cocher au moins une case")*7)+"x200")
        mdp_label.config(text = "")
    else :
        longueur = int(champ.get())
        for i in range(longueur):
            mdp += caractères[random.randint(0,len(caractères)-1)]
        label.config(text="Votre mot de passe est : " + mdp + "")
        mdp_label.config(text = mdp)
        fenetre.geometry(""+str(len("Votre mot de passe est : " + mdp + "")*7)+"x200")

def copier():
    fenetre.clipboard_clear()
    fenetre.clipboard_append(mdp_label.cget("text"))


#tkinter
fenetre = tk.Tk()
fenetre.title("Générateur de mdp")
fenetre.geometry("200x200")

champ = tk.Entry(fenetre, text="1")
champ.pack(fill="x")

bouton_valider = tk.Button(fenetre, text = "Valider", command = générer_mdp)
bouton_valider.pack(fill="x")

bouton_copier = tk.Button(fenetre, text = "Copier", command = copier)
bouton_copier.pack(fill="x")

label = tk.Label(fenetre, text="",bg="lightgray")
label.pack()

mdp_label = tk.Label(fenetre, text = "")


#caractères utilisés (case à cocher)
chiffres_is_true = tk.IntVar()
minuscules_is_true = tk.IntVar()
majuscules_is_true = tk.IntVar()
spéciaux_is_true = tk.IntVar()

case_chiffres = tk.Checkbutton(fenetre, text="  Chiffres  ", variable=chiffres_is_true)
case_chiffres.pack()

case_minuscules = tk.Checkbutton(fenetre, text="Minuscules", variable=minuscules_is_true)
case_minuscules.pack()

case_majuscules = tk.Checkbutton(fenetre, text="Minuscules", variable=majuscules_is_true)
case_majuscules.pack()

case_spéciaux = tk.Checkbutton(fenetre, text="Spéciaux", variable=spéciaux_is_true)
case_spéciaux.pack()



fenetre.mainloop()
