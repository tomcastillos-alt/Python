# 1

matriz = [ [10, 15, 20], [6, 7, 14] ]
cantantes = [
    {"nombre": "Enrique Martin Morales", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"}
]

ciudades = {
    "México": ["Ciudad de México", "Guadalajara", "Monterrey"],
    "Chile": ["Santiago", "Concepción", "Viña del Mar"]
}

coordenadas = [
    {"latitud": 9.9355431, "longitud": -84.9399704}
]

# 2

def iterarDiccionario(list):
    for diccionario in list:
        for llave, valor in diccionario.items():
            print(f"{llave} - {valor}")


cantantes = [
    {"nombre": "Ricky Martin", "pais": "Puerto Rico"},
    {"nombre": "Chayanne", "pais": "Puerto Rico"},
    {"nombre": "José José", "pais": "México"},
    {"nombre": "Juan Luis Guerra", "pais": "República Dominicana"}
]

iterarDiccionario(cantantes)


# 3 Ej A

def iterarDiccionario2(key, list):
    for diccionario in list:
        if key in diccionario:
            print(diccionario[key])
        else:
            print("Llave incorrecta.")

cantantes = [
    {"nombre": "Ricky Martin"},
    {"nombre": "Chayanne"},
    {"nombre": "José José"},
    {"nombre": "Juan Luis Guerra"}
]

iterarDiccionario2("nombre",cantantes)


# Ej 3 B

def iterarDiccionario3(key, list):
    for diccionario in list:
        if key in diccionario:
            print(diccionario[key])
        else:
            print("Llave incorrecta.")

paises = [
    { "pais": "Puerto Rico"},
    {"pais": "Puerto Rico"},
    {"pais": "México"},
    {"pais": "República Dominicana"}
]


iterarDiccionario3("pais",paises)


# Ej 4

costa_rica = {
    "ciudades": ["San José", "Limón", "Cartago", "Puntarenas"],
    "comidas": ["gallo pinto", "casado", "tamales", "chifrijo", "olla de carne"]
}

def imprimirInformacion(diccionario):
    for clave, lista in diccionario.items():
        print(f"{len(lista)} {clave.upper()}")
        for elemento in lista:
            print(elemento)
        print()

imprimirInformacion(costa_rica)


