#com tupla, faça o mesmo algoritmo da aula anterior
nome = input("Nome: ")
notas = ()
for i in range(1,4):
    nota = float(input(f"Nota {i}: "))
    notas = notas + (nota,) # forma de inserção de notas em tuplas

media = sum(notas)/3
if media >= 7:
            situacao = "Aprovado"
elif media >=5:
            situacao = "Em recuperação"
else:
    situacao ="Reprovado"
    
print (f"Nome do aluno:  {nome} ")
print (f"Notas {notas}")
print (f"Média de {media:.2f} ")
print (f"Situação {situacao}")

