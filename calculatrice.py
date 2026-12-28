import tkinter as tk
import math
fenetre = tk.Tk()
fenetre.title("Calculatrice")
fenetre.configure(bg="#2c2c2c")

fenetre.columnconfigure(0, minsize=30)
fenetre.columnconfigure(1, minsize=30)
fenetre.columnconfigure(2, minsize=30)
fenetre.columnconfigure(3, minsize=30)



ecran = tk.Entry(fenetre, width=20, font=("Times New Roman", 20), bg="#4f4f4f")
ecran.grid(row=0, column=0, columnspan=4)


def ajouter_valeur(valeur):
    ecran.insert("end", valeur)


bouton_1 = tk.Button(fenetre, text="1", width=5, height=2, command=lambda: ajouter_valeur("1"), bg="lightblue")
bouton_1.grid(row=4, column=0, sticky="nsew")

bouton_2 = tk.Button(fenetre, text="2", width=5, height=2, command=lambda: ajouter_valeur("2"), bg="lightblue")
bouton_2.grid(row=4, column=1, sticky="nsew")

bouton_3 = tk.Button(fenetre, text="3", width=5, height=2, command=lambda: ajouter_valeur("3"), bg="lightblue")
bouton_3.grid(row=4, column=2, sticky="nsew")

bouton_4 = tk.Button(fenetre, text="4", width=5, height=2, command=lambda: ajouter_valeur("4"), bg="lightblue")
bouton_4.grid(row=3, column=0, sticky="nsew")

bouton_5 = tk.Button(fenetre, text="5", width=5, height=2, command=lambda: ajouter_valeur("5"), bg="lightblue")
bouton_5.grid(row=3, column=1, sticky="nsew")

bouton_6 = tk.Button(fenetre, text="6", width=5, height=2, command=lambda: ajouter_valeur("6"), bg="lightblue")
bouton_6.grid(row=3, column=2, sticky="nsew")

bouton_7 = tk.Button(fenetre, text="7", width=5, height=2, command=lambda: ajouter_valeur("7"), bg="lightblue")
bouton_7.grid(row=2, column=0, sticky="nsew")

bouton_8 = tk.Button(fenetre, text="8", width=5, height=2, command=lambda: ajouter_valeur("8"), bg="lightblue")
bouton_8.grid(row=2, column=1, sticky="nsew")

bouton_9 = tk.Button(fenetre, text="9", width=5, height=2, command=lambda: ajouter_valeur("9"), bg="lightblue")
bouton_9.grid(row=2, column=2, sticky="nsew")

bouton_0 = tk.Button(fenetre, text="0", width=5, height=2, command=lambda: ajouter_valeur("0"), bg="lightblue")
bouton_0.grid(row=5, column=0, sticky="nsew")


bouton_plus = tk.Button(fenetre, text="+", width=5, height=2, command=lambda: ajouter_valeur("+"), bg="darkblue")
bouton_plus.grid(row=4, column=3, rowspan=2, sticky="ns, nsew")

bouton_moins = tk.Button(fenetre, text="-", width=5, height=2, command=lambda: ajouter_valeur("-"), bg="darkblue")
bouton_moins.grid(row=3, column=3, sticky="nsew")

bouton_fois = tk.Button(fenetre, text="x", width=5, height=2, command=lambda: ajouter_valeur("x"), bg="darkblue")
bouton_fois.grid(row=2, column=3, sticky="nsew")

bouton_divise = tk.Button(fenetre, text="/", width=5, height=2, command=lambda: ajouter_valeur("/"), bg="darkblue")
bouton_divise.grid(row=1, column=3, sticky="nsew")


bouton_virgule = tk.Button(fenetre, text=",", width=5, height=2, command=lambda: ajouter_valeur("."), bg="lightblue")
bouton_virgule.grid(row=5, column=1, sticky="nsew")


def racine_carre():
    try:
        expression = ecran.get()
        valeur = float(expression)

        if valeur < 0:
            ecran.delete(0, "end")
            ecran.insert("end", "Erreur")
            return

        resultat = math.sqrt(valeur)
        ecran.delete(0, "end")
        ecran.insert("end", str(resultat))

    except:
        ecran.delete(0, "end")
        ecran.insert("end", "Erreur")
bouton_squareroot = tk.Button(fenetre, text="√", width=5, height=2, command = racine_carre, bg="darkblue")
bouton_squareroot.grid(row=1, column=2, sticky="nsew")


def supprimer():
    texte = ecran.get()
    ecran.delete(0, "end")
    ecran.insert("end", texte[:-1])
bouton_supp = tk.Button(fenetre, text="<--", width=5, height=2, command = supprimer, bg="blue")
bouton_supp.grid(row=1, column=1, sticky="nsew")

def tout_supprimer():
    ecran.delete(0,"end")
bouton_tout_supp = tk.Button(fenetre, text="CE", width=5, height=2, command = tout_supprimer, bg="blue")
bouton_tout_supp.grid(row=1, column=0, sticky="nsew")



def calculer():
    expression = ecran.get()
    expression = expression.replace("x", "*")
    try:
        resultat = eval(expression)
        ecran.delete(0, "end")
        ecran.insert("end", str(resultat))
    except:
        ecran.delete(0, "end")
        ecran.insert("end", "Erreur")
bouton_egal = tk.Button(fenetre, text="=", width=5, height=2, command = calculer, bg="red")
bouton_egal.grid(row=5, column=2, sticky="nsew")


fenetre.mainloop() 


#idees a rajouter --> pouvoir passez de calculatrice simple avec les nbres et symboles opératoires simples à une calculatrice scientifique avce pi, trigo, .../  parenthèses