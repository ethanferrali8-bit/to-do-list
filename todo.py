# projet de faire une to-do-list lier a mon mac et mon iphone  fait par moi et claude pour les erreurs et certaine fonctionalitees
import tkinter as tk
from tkinter import ttk
from tkinter import messagebox
import json
init=tk.Tk()# initialisation de tkinter
def sauvegarder():
    with open("taches.json", "w", encoding="utf-8") as fichier:
        json.dump(liste.get(0, tk.END), fichier)

def supprimer_tache():
    liste.delete(validation_tache(num.get))
    num.delete(0,tk.END)
    sauvegarder()

def validation_tache(x):
    numeros=num.get()
    if numeros.isdigit()==False or numeros.strip() == "":
        tk.messagebox.showwarning(title="Attention", message="attention le champs remplie contient des lettre ou est vide ")
        num.delete(0,tk.END)
    elif numeros.isdigit()==True:
        return(numeros)

def selection(event):
    selectionner=liste.curselection()
    if  selectionner:
        liste.delete(selectionner[0])
    sauvegarder()

def lit_text(x,fensecondaire): 
    liste.insert(tk.END,x.get())
    #cochet=tk.BooleanVar()
    #check=tk.Checkbutton(fenetre,variable=cochet)
    #check.pack(pady=3)
    sauvegarder()
    fensecondaire.destroy()
    


def ouvre_fenetre_secondaire():
    fenetre_d_ajout=tk.Toplevel(init)
    text1=ttk.Label(fenetre_d_ajout,text="ajouter une tache")
    text1.pack(side="top")
    texte=tk.Entry(fenetre_d_ajout)
    texte.pack()
    bouton_ajoute=ttk.Button(fenetre_d_ajout,command=lambda:lit_text(texte,fenetre_d_ajout),text="ajoutez")#lambda permet de creer une fonction temporaire et la synthaxe est celle ci 
    bouton_ajoute.pack()
    bouton_fermer_fenetre_secondaire= ttk.Button(fenetre_d_ajout,command=fenetre_d_ajout.destroy  , text="fermez")
    bouton_fermer_fenetre_secondaire.pack(side="bottom")
    

fenetre=ttk.Frame(init,padding=22)#parametrage de la fenetre padding comme css espace entre les elements
fenetre.grid()#permet de faire l alignement des bouton et label .grid(.....)

titre=ttk.Label(fenetre,text="bienvenue que souhaitez vous planifiez aujourd'hui").pack(side="top")# generation du texte /label en x=O y=0

bouton_fermer=ttk.Button(fenetre,command=init.destroy , text="fermez").pack(side="bottom",pady=10)
bouton_ajout_de_taches=ttk.Button(fenetre,text="+",command=ouvre_fenetre_secondaire).pack(side="right")

liste= tk.Listbox(fenetre)
liste.pack()
liste.bind("<Double-Button-1>", selection)

try:
    with open("taches.json", "r", encoding="utf-8") as fichier:
        for tache in json.load(fichier):
            liste.insert(tk.END, tache)
except FileNotFoundError:
    pass  # premier lancement : rien à charger

num=tk.Entry(fenetre)
num.pack(padx=10)

bouton_suppression=ttk.Button(fenetre,command=lambda:supprimer_tache(),text="OK")
bouton_suppression.pack(side="bottom",pady=10)



fenetre.mainloop()

