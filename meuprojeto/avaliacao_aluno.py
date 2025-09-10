def situacao_aluno(lista_notas: list[float]) -> str:
    media_final = sum(lista_notas) / 4
    if media_final >= 7:
        return f"Média {media_final:.2f} → Aprovado"
    elif media_final >= 4:
        return f"Média {media_final:.2f} → Exame Final"
    else:
        return f"Média {media_final:.2f} → Reprovado"

if __name__ == "__main__":
    notas = [float(input(f"Nota {i+1}: ")) for i in range(4)]
    print(situacao_aluno(notas))
