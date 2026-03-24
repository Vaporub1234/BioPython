def dnaTorna(dna):
    rna=[]
    for i in range(len(dna)):
        if dna [i] == "T":
            rna.append("U")
        else:
            rna.append(dna[i])
    print("".join(x for x in rna))
dnaTorna("ATGACCAACATTCGAAAATCTCACCCCCTTATCAAGATCATCAACCACTCATTCATTGAT")
