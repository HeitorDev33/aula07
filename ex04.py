def imc(peso, altura):
    return peso / (altura * altura)

peso = float(input("Digite seu peso: "))
altura = float(input("Digite sua altura: "))

imcc = imc(peso,altura)

print(f"\nPeso: {peso}")
print(f"Altura: {altura}")
print(f"IMC; {imcc: .2f}")

if imcc < 16.9:
    classificacao = "Muito abaixo do peso"
elif imcc <= 18.4:
    classificacao = "Abaixo do peso"
elif imcc <=24.9:
    classificacao = "Peso normal"
elif imcc <= 29.9:
    classificacao = "Acima do peso"
elif imcc <= 34.9:
    classificacao = "Obesidade grau I"
elif imcc <= 40:
    classificacao = "Obesidade grau II"
else:
    classificacao = "Obesidade grau III"

print(f"Classificação: {classificacao}")