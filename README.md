# 🧪 C++ & Python QA Test Suite

Projeto focado em **Garantia de Qualidade de Software (QA)** e **Automação de Testes**, combinando lógica implementada em **C++** testada por meio de scripts em **Python (`pytest`)**.

---

## 🎯 Objetivo
Demonstrar a aplicação de técnicas formais de testes de software sobre código nativo:
- **Análise de Valor Limite (AVL):** Mapeamento e teste dos limites extremos de entradas válidas/inválidas.
- **Testes Unitários:** Validação automatizada em múltiplos cenários de negócio com parametrização de dados.
- **Tratamento de Erros:** Validação de retorno contra comportamentos não permitidos (ex.: divisão por zero).

---

## 🛠️ Tecnologias
* **Linguagens:** C++, Python 3
* **Framework de QA:** PyTest + CTypes (Integração C++/Python)
* **IDE:** VS Code (Ambiente Windows/Linux compatível)
* **CI/CD:** GitHub Actions (Execução de suíte automatizada a cada commit)

---

## 💻 Como Executar no VS Code (Windows)

### 1. Pré-requisitos
* **Python 3** instalado e configurado no PATH.
* Compilador **C++ (`g++`)** disponível no PATH (ex.: MinGW-w64).
* Pacote de testes do Python instalado:
  ```cmd
  pip install pytest