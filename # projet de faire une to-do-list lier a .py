# projet de faire une to-do-list lier a mon mac et mon iphone 
import tkinter as tk
from tkinter import ttk
init=tk.Tk()# initialisation de tkinter
def ouvre_fenetre_secondaire():
    fenetre_d_ajout=tk.Toplevel(init)
    ttk.Label(fenetre_d_ajout,text="ajouter une tache").pack(side="top")
    tk.Text(fenetre_d_ajout,width=30,height=10).pack()
    ttk.Button(fenetre_d_ajout,command=fenetre_d_ajout.destroy , text="fermez").pack(side="bottom")
fenetre=ttk.Frame(init,padding=22)#parametrage de la fenetre padding comme css espace entre les elements
fenetre.grid()#permet de faire l alignement des bouton et label .grid(.....)
titre=ttk.Label(fenetre,text="bienvenue que souhaitez vous planifiez aujourd'hui").pack()# generation du texte /label en x=O y=0
bouton_fermer=ttk.Button(fenetre,command=init.destroy , text="fermez").pack(side="bottom",pady=10)

bouton_ajout_de_taches=ttk.Button(fenetre,text="+",command=ouvre_fenetre_secondaire).pack(side="right")
fenetre.mainloop()

