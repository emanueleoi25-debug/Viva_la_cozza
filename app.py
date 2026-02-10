#Interfaccie garfiche

import tkinter as tk

def saluta():
    print("Devetak ESPLODI")

def ohyes():
    print("Mattia gay")

def mostra():
    testo=input_testo.get()
    etichetta.config(text=testo)


root = tk.Tk()   #Crea un oggetto con il construttare della libreria 
root.title("Pulsante")

etichetta=tk.Label(root, text="Scrivi qualcosa e premi il pulsante")
etichetta.pack(padx=20, pady=10)

input_testo=tk.Entry(root)
input_testo.pack(padx=20, pady=5)

bottone = tk.Button(root, text="Mostra testo", command=mostra)
bottone.pack()  #Mostra il pulsante nella finestra

# bottone2 = tk.Button(root, text="Oh Yes daddy click me!!!", command=ohyes)
# bottone2.pack()


root.mainloop()