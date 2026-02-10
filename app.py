#GUI

import tkinter as tk


def calcola():
    try:
        num1=int(input1.get())
        num2=int(input2.get())
        ris= num1 + num2
        etichetta.config(text=ris, fg="blue")

    except ValueError:
        print("Inserisci dei cazzo di numeri coglione!!")


root = tk.Tk()   #Crea un oggetto con il construttare della libreria 
root.title("Pulsante")

etichetta=tk.Label(root, text="Inserisci due numeri da sommare")   #
etichetta.pack(padx=20, pady=10) #i parametri sono la posizione in pixel in coordinate X,Y

input1=tk.Entry(root)
input1.pack(padx=20, pady=10) #Entry funziona come Input

input2=tk.Entry(root)
input2.pack(padx=20, pady=10)


bottone = tk.Button(root, text="Mostra testo", command=calcola)
bottone.grid(row=0, column=1, padx=20, pady=10)  #Mostra il pulsante nella finestra


root.mainloop()


#POSIZIONE PULSANTI
# root=tk.Tk()
# root.title("pulsanti affincati")

# b2=tk.Button(root, text="p1")
# b2.pack(side="left", padx=10, pady=20)

# b2=tk.Button(root, text="p2")
# b2.pack(side="right", padx=10, pady=20)
