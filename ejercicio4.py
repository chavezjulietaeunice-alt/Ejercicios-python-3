palabra = input("Ingrese una palabra: ")

# Invertimos la palabra con slicing
invertida = palabra[::-1]

if palabra == invertida:
    print("Es un palíndromo")
else:
    print("No es un palíndromo")