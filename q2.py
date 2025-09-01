# Notas de uma turma
alunos = int(input("Quantos alunos a turma tem: "))
notas = 0
acima = 0 
abaixo = 0
for i in range(1, alunos + 1):
    n = int(input(f"Digite a nota do aluno {i}: "))
    notas += n
    if n >= 6:
        acima += 1
    if n < 6:
        abaixo += 1
media = notas/alunos
print(f"A média da turma foi: {media}, {abaixo} alunos ficaram abaixo da média e {acima} alunos ficaram acima")
        
    