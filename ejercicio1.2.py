# Definimos la lista de diccionarios
personas = [
    {"nombre": "Ana", "edad": 20},
    {"nombre": "Luis", "edad": 25},
    {"nombre": "Sofía", "edad": 22}
]

# Recorremos la lista
for persona in personas:
    # Recorremos cada diccionario
    for clave, valor in persona.items():
        print(clave, ":", valor)
    print("---")