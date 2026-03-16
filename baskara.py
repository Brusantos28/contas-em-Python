import math
a = float(input("Coloque um numero que equivale a A: "))
b= float(input("Coloque um numero que equivale a B: "))
c = float(input("Coloque um numero que equivale a C: "))
def calcular_bhaskara(a, b, c):

    delta = b**2 - 4*a*c
    
    if a == 0:
        return "O coeficiente 'a' não pode ser zero."
    elif delta < 0:
        return "A equação não possui raízes reais (Delta negativo)."
    else:
        # Calcula as duas raízes
        x1 = (-b + math.sqrt(delta)) / (2*a)
        x2 = (-b - math.sqrt(delta)) / (2*a)
        return x1, x2



resultado = calcular_bhaskara(a, b, c)
print(f"Raízes: {resultado}")