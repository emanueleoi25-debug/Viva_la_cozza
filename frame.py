import tkinter as tk


root=tk.Tk()
root.title("Esempio Frame")

frame_pulsanti=tk.Frame(root)
frame_pulsanti.pack(pady=20)

b1=tk.Button(frame_pulsanti, text="ok")
b1.pack(side="left", padx=10)

b2=tk.Button(frame_pulsanti, text="annulla")
b2.pack(side="left", padx=10)

root.mainloop()