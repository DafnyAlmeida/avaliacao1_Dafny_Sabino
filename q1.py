# IMC
peso = int(input("Digite seu peso em quilograma (kg): "))
altura = float(input("Digite sua altura em metros (m): "))
imc = round(peso/altura**2, 2)
if imc < 18.5:
    print("Abaixo do peso")
elif 18.5 <= imc <= 25:
    print("Peso normal")
elif 25 <= imc <= 30:
    print("Sobrepeso")
elif imc >= 30:
    print("Obesidade")