def listar_divisores(valor: int):
    return [num for num in range(1, valor + 1) if valor % num == 0]

if __name__ == "__main__":
    numero = int(input("Informe um número: "))
    print("Divisores encontrados:", listar_divisores(numero))
