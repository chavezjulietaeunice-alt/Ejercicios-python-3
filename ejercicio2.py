# Definimos una función con parámetros y retorno
def sumar(a, b):
    return a + b

# Función que captura varios valores
def pedir_numeros():
    x = int(input("Ingrese un número: "))
    y = int(input("Ingrese otro número: "))
    return x, y  # devuelve dos valores

# Uso de las funciones
n1, n2 = pedir_numeros()
resultado = sumar(n1, n2)

print("Resultado:", resultado)