i=1
while i<=10:
    print(f" -----Aluno {i} ----")
    nome = input ("Digite o nome do aluno: ")
    notas = []
    #loop para ler as 3 notas
    for j in range (1,4):
        nota = float(input(f"Digite a nota {j}: "))
        notas.append(nota)
        
    media = (notas[0]+ notas[1] + notas[2]) /3
    #media = sum(notas)/3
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
    i = i + 1
