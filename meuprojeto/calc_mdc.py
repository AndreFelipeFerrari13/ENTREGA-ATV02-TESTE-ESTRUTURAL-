def calcular_mdc(primeiro: int, segundo: int) -> int:
    while segundo != 0:
        primeiro, segundo = segundo, primeiro % segundo
    return primeiro

if __name__ == "__main__":
    a = int(input("Digite o primeiro valor: "))
    b = int(input("Digite o segundo valor: "))
    print("Máximo Divisor Comum:", calcular_mdc(a, b))
