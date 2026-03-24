from Bio import SeqIO
from matplotlib import pylab

#Los parametros se pueden cambiar: por ejemplo .GenBank o entrar a la pagina 
longitudes = [len(rec) for rec in SeqIO.parse("viola_tricolor.fasta", "fasta")]


pylab.hist(longitudes, bins=20)
pylab.title(
    "%i Secuencias\nTamaños desde %i a %i" % (len(longitudes), min(longitudes), max(longitudes))
)
pylab.xlabel("Tamaño de secuencias (bp)")
pylab.ylabel("Recuento")
pylab.show()
