# Calculadora simples

def calculadora():
    print("Calculadora simples")
    print("Operações: + - * /")
    print("Digite 'sair' para encerrar\n")

    while True:
        try:
            num1 = float(input("Primeiro número: "))
            operador = input("Operador (+, -, *, /): ").strip()
            num2 = float(input("Segundo número: "))

            if operador == "+":
                resultado = num1 + num2
            elif operador == "-":
                resultado = num1 - num2
            elif operador == "*":
                resultado = num1 * num2
            elif operador == "/":
                if num2 == 0:
                    print("Erro: divisão por zero!\n")
                    continue
                resultado = num1 / num2
            else:
                print("Operador inválido. Use +, -, * ou /\n")
                continue

            print(f"Resultado: {resultado}\n")

        except ValueError:
            print("Digite apenas números válidos.\n")
        except KeyboardInterrupt:
            print("\nAté logo!")
            break


if __name__ == "__main__":
    calculadora()
