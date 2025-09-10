from abc import ABC, abstractmethod

# === Interface de Operação (Princípio de Segregação de Interface - SOLID) ===
class Operacao(ABC):
    @abstractmethod
    def calcular(self, numero1, numero2):
        pass

# === Implementações das Operações (Princípio de Responsabilidade Única) ===
class Soma(Operacao):
    def calcular(self, numero1, numero2):
        return numero1 + numero2

class Subtracao(Operacao):
    def calcular(self, numero1, numero2):
        return numero1 - numero2

class Multiplicacao(Operacao):
    def calcular(self, numero1, numero2):
        return numero1 * numero2

class Divisao(Operacao):
    def calcular(self, numero1, numero2):
        if numero2 == 0:
            return "Erro: divisão por zero"
        return numero1 / numero2

# === Calculadora (Princípio de Inversão de Dependência e Extensibilidade) ===
class Calculadora:
    def __init__(self):
        # Dicionário para mapear opção para classe de operação
        self.operacoes = {
            "1": Soma(),
            "2": Subtracao(),
            "3": Multiplicacao(),
            "4": Divisao()
        }

    def executar_operacao(self, escolha, numero1, numero2):
        operacao = self.operacoes.get(escolha)
        if operacao:
            return operacao.calcular(numero1, numero2)
        else:
            return "Opção inválida"

# === Função principal para interface com usuário ===
def main():
    calc = Calculadora()

    print("=== Calculadora Simples em Python ===")

    while True:
        print("\nSelecione a operação desejada:")
        print("1 - Soma")
        print("2 - Subtração")
        print("3 - Multiplicação")
        print("4 - Divisão")
        print("0 - Sair")

        escolha = input("Digite a opção: ")

        if escolha == "0":
            print("Encerrando a calculadora...")
            break

        try:
            numero1 = float(input("Digite o primeiro número: "))
            numero2 = float(input("Digite o segundo número: "))
        except ValueError:
            print("Erro: Digite apenas números válidos.")
            continue

        resultado = calc.executar_operacao(escolha, numero1, numero2)
        print("Resultado:", resultado)

if __name__ == "__main__":
    main()

