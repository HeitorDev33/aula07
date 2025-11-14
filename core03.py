def somar(a,b):
    return a + b

def subtrair(c,d):
    return c - d

def multiplicar(g,h):
    return g * h

def dividir(e,f):
    if f !=0:
        return e / f
    else:
      return "Erro: divisão por zero"

def media(i,j):
    return (i + j) / 2

# Programa principal
print("==Calculadora de Operações com Dois números==")

#entrada de dados
num1 = int(input("Digite o 1º número: "))
num2 = int(input("Digite o 2º número: "))

#calculos
soma = somar(num1,num2)
subtracao = subtrair(num1,num2)
multiplicacao = multiplicar(num1,num2)
divisao = dividir(num1,num2)
media_valor = media(num1,num2)

#saida de resultados
print("--Resultados--")
print(f"Soma: {soma}")
print(f"Subtração: {subtracao}")
print(f"Multiplicaçaõ: {multiplicacao}")
print(f"Divisão: {divisao}")
print(f"Média: {media_valor}")