numeros = list(range(1, 11))

# Mostrar los números en orden inverso separados por comas
numeros.reverse()
print(", ".join(map(str, numeros)))