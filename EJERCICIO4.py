'''*/Lista= [1,2,4,5]
Lista.insert(2,3) #agrega nuevo elemento en la posicion 2 el numero 3
print(Lista)
#Agregar elementos al final de la lista
Lista.extend([6,7,8])
print(Lista)
'''
# Pedir al usuario los números ganadores
numeros = []

# Supongamos que la lotería tiene 6 números
for i in range(6):
    numero = int(input(f"Introduce el número ganador {i + 1}: "))
    numeros.append(numero)

# Ordenar la lista de menor a mayor
numeros.sort()

# Mostrar los números ordenados
print("\nLos números ganadores ordenados de menor a mayor son:")
print(numeros)


