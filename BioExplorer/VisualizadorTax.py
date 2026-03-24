import tkinter as tk
import customtkinter as ctk
from Bio import Entrez
from tkinter import ttk, messagebox

class BioExplorerApp:
    # Diccionario para traducir rangos taxonómicos al español
    TAXONOMIC_RANKS_ES = {
        "superkingdom": "Superreino",
        "kingdom": "Reino",
        "phylum": "Filo",
        "class": "Clase",
        "order": "Orden",
        "family": "Familia",
        "genus": "Género",
        "species": "Especie",
        "subspecies": "Subespecie",
        "no rank": "Sin rango"
    }

    # Orden taxonómico estándar
    TAXONOMIC_ORDER = [
        "superkingdom", "kingdom", "phylum", "class", "order",
        "family", "genus", "species", "subspecies"
    ]

    def __init__(self, root):
        self.root = root
        self.root.title("BioExplorer")
        self.root.geometry("1000x700")

        # Configurar tema oscuro de CustomTkinter
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("dark-blue")

        # Configurar correo para NCBI (requerido)
        Entrez.email = "tu_email@example.com"  # ¡Reemplaza con tu correo real!

        # Configurar fuente Poppins
        try:
            self.font_normal = ctk.CTkFont(family="Poppins", size=14)
            self.font_heading = ctk.CTkFont(family="Poppins", size=18, weight="bold")
        except:
            self.font_normal = ctk.CTkFont(family="Helvetica", size=14)
            self.font_heading = ctk.CTkFont(family="Helvetica", size=18, weight="bold")

        # Fondo oscuro para la ventana
        self.root.configure(bg="#1f252a")

        # Pestañas
        self.notebook = ctk.CTkTabview(self.root, fg_color="#1f252a", segmented_button_fg_color="#2b2b2b",
                                       segmented_button_selected_color="#4CAF50", text_color="#E0E0E0",
                                       segmented_button_selected_hover_color="#66BB6A")
        self.notebook.pack(expand=True, fill="both", padx=20, pady=20)

        # Añadir pestañas
        self.tab_taxonomy = self.notebook.add("Taxonomía")
        self.tab_molecular = self.notebook.add("Visualización Molecular")
        self.tab_genomic = self.notebook.add("Análisis Genómico")

        # Pestaña Taxonomía
        self.setup_taxonomy_tab()

    def setup_taxonomy_tab(self):
        # Título
        title_label = ctk.CTkLabel(self.tab_taxonomy, text="Explorador de Taxonomía",
                                   font=self.font_heading, text_color="#E0E0E0")
        title_label.pack(pady=10)

        # Marco de búsqueda
        self.search_frame = ctk.CTkFrame(self.tab_taxonomy, fg_color="#2b2b2b", corner_radius=10)
        self.search_frame.pack(fill="x", padx=20, pady=10)

        # Etiqueta y entrada de búsqueda
        ctk.CTkLabel(self.search_frame, text="Nombre de especie:", font=self.font_normal,
                     text_color="#E0E0E0").grid(row=0, column=0, padx=10, pady=10, sticky="w")
        self.search_entry = ctk.CTkEntry(self.search_frame, width=300, font=self.font_normal,
                                         placeholder_text="Ej: Anas platyrhynchos",
                                         fg_color="#333333", text_color="#E0E0E0",
                                         border_color="#4CAF50", corner_radius=10)
        self.search_entry.grid(row=0, column=1, padx=10, pady=10, sticky="w")
        
        # Botones
        ctk.CTkButton(self.search_frame, text="Buscar", font=self.font_normal,
                      fg_color="#4CAF50", hover_color="#66BB6A", corner_radius=10,
                      command=self.search_species).grid(row=0, column=2, padx=5, pady=10)
        ctk.CTkButton(self.search_frame, text="Limpiar", font=self.font_normal,
                      fg_color="#4CAF50", hover_color="#66BB6A", corner_radius=10,
                      command=self.clear_search).grid(row=0, column=3, padx=5, pady=10)

        # Mensaje de estado
        self.status_label = ctk.CTkLabel(self.tab_taxonomy, text="Listo para buscar",
                                         font=self.font_normal, text_color="#4CAF50")
        self.status_label.pack(pady=10)

        # Árbol taxonómico (usamos ttk.Treeview porque CustomTkinter no tiene equivalente)
        style = ttk.Style()
        style.configure("Treeview", font=("Poppins", 12), rowheight=25,
                        background="#333333", foreground="#E0E0E0", fieldbackground="#333333")
        style.configure("Treeview.Heading", font=("Poppins", 14, "bold"),
                        background="#2b2b2b", foreground="#E0E0E0")
        style.map("Treeview", background=[("selected", "#555555")])

        self.tree = ttk.Treeview(self.tab_taxonomy, columns=("Rank", "Name"), show="headings", style="Treeview")
        self.tree.heading("Rank", text="Rango")
        self.tree.heading("Name", text="Nombre")
        self.tree.column("Rank", width=150)
        self.tree.column("Name", width=400)
        self.tree.pack(expand=True, fill="both", padx=20, pady=10)

    def clear_search(self):
        """Limpia el campo de búsqueda y el Treeview."""
        self.search_entry.delete(0, tk.END)
        self.tree.delete(*self.tree.get_children())
        self.status_label.configure(text="Listo para buscar", text_color="#4CAF50")

    def search_species(self):
        species = self.search_entry.get().strip()
        if not species:
            self.status_label.configure(text="Por favor, ingrese un nombre de especie", text_color="#FF5555")
            return

        self.status_label.configure(text="Buscando...", text_color="#4CAF50")
        self.tree.delete(*self.tree.get_children())

        try:
            # Buscar ID taxonómico
            handle = Entrez.esearch(db="taxonomy", term=species)
            record = Entrez.read(handle)
            handle.close()

            if not record["IdList"]:
                self.status_label.configure(text=f"No se encontró la especie '{species}'", text_color="#FF5555")
                return

            tax_id = record["IdList"][0]
            handle = Entrez.efetch(db="taxonomy", id=tax_id, retmode="xml")
            taxonomy = Entrez.read(handle)
            handle.close()

            if not taxonomy:
                self.status_label.configure(text="Error al obtener datos taxonómicos", text_color="#FF5555")
                return

            # Extraer y ordenar jerarquía taxonómica
            lineage = taxonomy[0].get("LineageEx", [])
            lineage_dict = {item.get("Rank", "no rank"): item.get("ScientificName", "Sin nombre") for item in lineage}
            for rank in self.TAXONOMIC_ORDER:
                if rank in lineage_dict:
                    rank_es = self.TAXONOMIC_RANKS_ES.get(rank, "Sin rango")
                    self.tree.insert("", "end", values=(rank_es, lineage_dict[rank]))

            self.status_label.configure(text=f"Especie encontrada: {species}", text_color="#4CAF50")

        except Exception as e:
            self.status_label.configure(text=f"Error: {str(e)}", text_color="#FF5555")
            messagebox.showerror("Error", f"No se pudo conectar con NCBI: {str(e)}")

if __name__ == "__main__":
    root = ctk.CTk()  # Corregido a CTk
    app = BioExplorerApp(root)
    root.mainloop()