import tkinter as tk


root=tk.Tk()
root.title("Esempio Frame")

frame_pulsanti=tk.Frame(root)
frame_pulsanti.grid(row=0, column=0, pady=20)

b1=tk.Button(frame_pulsanti, text="ok")
b1.grid(row=0, column=0, padx=10)

b2=tk.Button(frame_pulsanti, text="annulla")
b2.grid(row=0, column=1, padx=10)

root.mainloop()