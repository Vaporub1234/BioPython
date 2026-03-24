from Bio import AlignIO
from Bio.Phylo.TreeConstruction import DistanceCalculator, DistanceTreeConstructor
from Bio import Phylo

tree_file = "tree_output.nwk"
Phylo.write(tree, tree_file, format="newick")

print(f"Árbol exportado como {tree_file}")
