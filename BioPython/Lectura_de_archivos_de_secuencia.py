from Bio import SeqIO

#Lectura de FASTA
"""from Bio import SeqIO

for seq_record in SeqIO.parse("viola_tricolor.fasta", "fasta"):
    print(seq_record.id)  #Devuelve el ID identificador
    print(seq_record.description) #Devuelve la descripción
    print(repr(seq_record.seq))  #Devuelve la secuencia
    print(len(seq_record))  #Devuelve la longitud de la secuencia
"""

#Lectura individual

entradas = SeqIO.parse("viola_tricolor.fasta", "fasta")

print("LA PRIMERA ENTRADA:")
primera_entrada = next(entradas)
print(primera_entrada.id)
print(primera_entrada.description)
print(len(primera_entrada))

print("LA SEGUNDA ENTRADA:")
segunda_entrada = next(entradas)
print(segunda_entrada.id)
print(segunda_entrada.description)
print(len(segunda_entrada))
