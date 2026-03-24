from Bio.Seq import Seq

#Lo hice yo :D
print("--¡Bienvenido al Secuenciador!--")

print(" 1. Obtener hebra molde",
      "2. Transcripción",
      "3. Transcripción inversa",
      "4. Traduccion",
      "5. Salir")

#Crea las hebras codificante y molde
opcion_user = int(input("Seleccione una opcion: "))

if opcion_user == 3:
    entrada_user = input("Ingrese el ARN: ")
else:
    entrada_user = input("Ingrese la hebra: ")
hebra = Seq(entrada_user)

if opcion_user == 1:
    entrada_user = hebra
    seq_molde = entrada_user.reverse_complement()
    print(seq_molde)
elif opcion_user == 2:
    entrada_user = hebra
    seq_molde = entrada_user.transcribe()
    print(seq_molde)
elif opcion_user == 3:
    seq_molde = hebra
    ARN_mensajero = seq_molde.back_transcribe()
    print(ARN_mensajero)
elif opcion_user == 4:
    entrada_user = hebra
    seq_molde = entrada_user.reverse_complement()
    ARN_mensajero = entrada_user.transcribe()
    proteina= ARN_mensajero.translate()
    print(proteina)
elif opcion_user == 5:
    print("--¡Adios!--")

