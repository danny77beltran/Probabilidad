import random


print("Cantidad de intentos\n")
lanzamiento= int(input("Ingrese el numero\n"))

contador = {1:0,2:0,3:0,4:0,5:0,6:0}

for i in range(1,lanzamiento +1):
    resultado= random.randint(1,6)
    print(f"Lanzamientos {i} {resultado}")
    
    contador[resultado] +=1
print("\n")
print("Resultados por caras:")
for cara, cantidad in contador.items():
    print(f"Caras {cara}:  {cantidad} veces")