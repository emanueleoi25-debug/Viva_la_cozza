#Interfaccie garfiche

import tkinter as tk

def saluta():
    print("Devetak ESPLODI")

def ohyes():
    print("Mattia gay")


root = tk.Tk()   #Crea un oggetto con il construttare della libreria 
root.title("Pulsante")


bottone = tk.Button(root, text="Please click me!!", command=saluta)
bottone.pack()  #Mostra il pulsante nella finestra

bottone2 = tk.Button(root, text="Oh Yes daddy click me!!!", command=ohyes)
bottone2.pack()


root.mainloop()