# projet de faire une to-do-list lier a mon mac et mon iphone 
import tkinter as tk
from tkinter import ttk
init=tk.Tk()# initialisation de tkinter

def lit_text(x): 
    liste.insert(tk.END,x.get())
    return(x.get())
   
    
def ouvre_fenetre_secondaire():
    fenetre_d_ajout=tk.Toplevel(init)
    text1=ttk.Label(fenetre_d_ajout,text="ajouter une tache")
    text1.pack(side="top")
    texte=tk.Entry(fenetre_d_ajout)
    texte.pack()
    bouton_ajoute=ttk.Button(fenetre_d_ajout,command=lambda:lit_text(texte),text="ajoutez")#lambda permet de creer une fonction temporaire et la synthaxe est celle ci 
    bouton_ajoute.pack()
    bouton_fermer_fenetre_secondaire= ttk.Button(fenetre_d_ajout,command=fenetre_d_ajout.destroy  , text="fermez")
    bouton_fermer_fenetre_secondaire.pack(side="bottom")
    

fenetre=ttk.Frame(init,padding=22)#parametrage de la fenetre padding comme css espace entre les elements
fenetre.grid()#permet de faire l alignement des bouton et label .grid(.....)

titre=ttk.Label(fenetre,text="bienvenue que souhaitez vous planifiez aujourd'hui").pack()# generation du texte /label en x=O y=0

bouton_fermer=ttk.Button(fenetre,command=init.destroy , text="fermez").pack(side="bottom",pady=10)
bouton_ajout_de_taches=ttk.Button(fenetre,text="+",command=ouvre_fenetre_secondaire).pack(side="right")

liste= tk.Listbox(fenetre)
liste.pack()

fenetre.mainloop()

