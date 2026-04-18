import random
cruces=0
caras=0

print("\n")
print("Cantidad de intentos")
lanzamientos=int(input("Ingrese el numero de lanzamientos\n"))

for i in range(1,lanzamientos +1):
    resultado= random.choice(["cara","cruz"])
    if resultado=="cara":
        caras +=1
    else:
        cruces +=1
    
    print(f"Lanzamiento {i}  {resultado}")
print("\n")
print("Numero de veces que salio:\n")
print("Cara:",caras)
print("Cruces:",cruces)