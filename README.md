# 📌 Calculadora Simples em Python

Este é um projeto de **calculadora simples** desenvolvida em Python, utilizando **Programação Orientada a Objetos (POO)** e aplicando alguns princípios do **SOLID**.

---

## ✨ Funcionalidades
- Soma de dois números  
- Subtração de dois números  
- Multiplicação de dois números  
- Divisão de dois números (com tratamento para divisão por zero)  
- Validação de entrada (somente números são aceitos)  
- Estrutura de código extensível (fácil adicionar novas operações)  

---

## 🛠 Tecnologias utilizadas
- **Python 3.x**  
- **Programação Orientada a Objetos (POO)**  
- Princípios do **SOLID** aplicados:
  - **SRP (Single Responsibility Principle)** → cada classe tem uma responsabilidade única  
  - **ISP (Interface Segregation Principle)** → uso de interface `Operacao` para padronizar operações  
  - **DIP (Dependency Inversion Principle)** → a classe `Calculadora` depende da abstração (`Operacao`) e não das implementações diretamente  

---

## 🚀 Como executar o projeto

1. Clone este repositório:
   ```bash
   git clone https://github.com/Rianz1n/calculadora-python.git
   cd calculadora-python

python main.py

📂 Estrutura do projeto
calculadora-python/
│── main.py        # Código principal da calculadora
│── README.md      # Documentação do projeto
│── .gitignore     # Arquivos e pastas ignorados pelo Git

📖 Exemplo de uso:
=== Calculadora Simples em Python ===

Selecione a operação desejada:
1 - Soma
2 - Subtração
3 - Multiplicação
4 - Divisão
0 - Sair

Digite a opção: 1
Digite o primeiro número: 10
Digite o segundo número: 5
Resultado: 15.0

🧑‍💻 Autor:
Projeto desenvolvido por [Rianzin](https://github.com/Rianz1n) para fins de aprendizado em Python, POO e boas práticas de código.
