# 1. Imprime "Hola, mundo"
print("Hola, mundo")

# 2. Imprime "Hola, Valeria" con el nombre en una variable
nombre = "Valeria"
print(nombre) # con una coma
print(f"Hola, ", nombre) # con un +

# 3. Imprimir "Hola 156!" con el número en una variable
numero = 156
print(f"Hola , {numero}") # con una coma
print(f"Hola, {numero}") # con un + -- este debería arrojar un error!, corrígelo con conversión

# 4. Imprimir "Me encanta comer tacos y arepas" con las comidas en variables
comida1 = "tacos"
comida2 = "arepas"
print(f"Me encanta comer {comida1} y {comida2}") # con .format()
print(f"Me encanta comer {comida1} y {comida2}") # con una cadena f