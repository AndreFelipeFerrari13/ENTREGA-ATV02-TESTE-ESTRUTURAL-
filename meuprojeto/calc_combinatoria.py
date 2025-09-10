def fatorial_numero(valor: int) -> int:
    resultado = 1
    for i in range(2, valor + 1):
        resultado *= i
    return resultado

def combinacao(n: int, k: int) -> int:
    if n > k:
        raise ValueError("Erro: n não pode ser maior que k.")
    return fatorial_numero(k) // (fatorial_numero(n) * fatorial_numero(k - n))

if __name__ == "__main__":
    n = int(input("Digite n: "))
    k = int(input("Digite k: "))
    print(f"Combinação C({n}, {k}) =", combinacao(n, k))
