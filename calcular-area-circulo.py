import math

# Paso 1: Solicitar al usuario que ingrese el radio del circulo

radio = float (input("Por favor, ingrese el radio del círculo: "))

#Paso 2: Cacular el área del círculo utilizando la fórmula area = pi * radio^2

area = math.pi * (radio**2)

#Paso 3:  Mostrar al usuario el área calculada. 

print("El área del circulo con radio", radio, "es: ", area)

