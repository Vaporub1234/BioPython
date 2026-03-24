#import tkinter as tk
#from tkinter import ttk

#Para Crear una Ventana
#root = tk.Tk()
#root.title("BioExplorer")
#root.geometry("800x600")

#Para crear pestañas de visualizacion
#notebook = ttk.Notebook(root)
#tab1 = ttk.Frame(notebook)
#tab2 = ttk.Frame(notebook)
#notebook.add(tab1, text="Taxonomia")
#notebook.add(tab2, text="Visualización Molecular")
#notebook.pack(expand=True, fill="both")

#Para Hacer un Buscador
#search_label = tk.Label(tab1, text="Buscar Especie")
#search_label.pack(pady=10)
#search_entry = tk.Entry (tab1)
#search_entry.pack()

#root.mainloop()

import customtkinter as ctk
root = ctk.CTk()
root.title("Prueba CustomTkinter")
root.geometry("400x300")
label = ctk.CTkLabel(root, text="¡Hola, CustomTkinter!", font=("Poppins", 16))
label.pack(pady=20)
root.mainloop()