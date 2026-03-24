import py3Dmol

# Carga de la proteína desde el PDB (por ID)
pdb_id = '6JIX'

# Crea el visor
view = py3Dmol.view(query='pdb:' + pdb_id)
view.setStyle({'cartoon': {'color': 'spectrum'}})
view.zoomTo()

# Exportar como HTML
html = view._make_html()
with open("proteina_3D.html", "w") as f:
    f.write(html)

print("Archivo HTML generado: proteina_3D.html")
