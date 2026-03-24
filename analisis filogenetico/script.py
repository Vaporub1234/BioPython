from Bio import AlignIO
from Bio.Phylo.TreeConstruction import DistanceCalculator, DistanceTreeConstructor
from Bio import Phylo

# Cargar la alineación
alignment = AlignIO.read("analisis filogenetico\\aligned.fasta", "fasta")

# Crear un calculador de distancias (por identidad, puede usar otros modelos como "blastn", "trans", etc.)
calculator = DistanceCalculator("identity")

# Calcular la matriz de distancias
distance_matrix = calculator.get_distance(alignment)

# Crear el árbol usando UPGMA o Neighbor Joining
constructor = DistanceTreeConstructor(calculator)
tree = constructor.upgma(distance_matrix)

# Dibujar el árbol
Phylo.draw(tree)

tree_file = "tree_output.nwk"
Phylo.write(tree, tree_file, format="newick")

print(f"Árbol exportado como {tree_file}")

