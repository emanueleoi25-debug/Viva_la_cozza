#Interfaccie garfiche

import tkinter as tk

def saluta():
    print("Devetak ESPLODI")

root = tk.Tk()
root.title("Pulsante")

bottone = tk.Button(root, text="Saluta", command=saluta)
bottone.pack()

root.mainloop()