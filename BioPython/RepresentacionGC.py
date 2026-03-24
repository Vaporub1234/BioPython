from Bio import SeqIO
from Bio.SeqUtils import gc_fraction
from matplotlib import pylab

#Modifiqué el codigo pq GC era obsoleto :D
valores_GC = sorted(gc_fraction(rec.seq) for rec in SeqIO.parse("viola_tricolor.fasta", "fasta"))
pylab.plot(valores_GC, linewidth= 3, color= "red")
pylab.title(
    "%i Secuencias\nGC%% desde %0.1f a %0.1f"
    % (len(valores_GC), min(valores_GC), max(valores_GC))
)
pylab.xlabel("Genes")
pylab.ylabel("GC%")
pylab.show()
