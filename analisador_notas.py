def analisar_turma(notas):
    media = sum(notas) / len(notas)
    maior = max(notas)
    menor = min(notas)
    return media, maior, menor
notas_aluno = []
quantidade = int(input("quantas notas queres registrar? "))
for i in range(1, quantidade + 1):
    nota = float(input(f"digita a {i}ª nota: "))
    notas_aluno.append(nota)
media, maior, menor = analisar_turma(notas_aluno)
print(f"\nNotas registadas: {notas_aluno}")
print(f"Média geral: {media:.1f}")
print(f"Maior nota: {maior} | Menor nota: {menor}")