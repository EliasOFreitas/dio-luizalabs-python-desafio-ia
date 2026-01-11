# Laboratório de Lógica em Python (IA) 🧪

Este repositório contém uma coleção de scripts desenvolvidos para exercitar a lógica de programação, manipulação de tipos primitivos e tratamento de strings. Todo o código foi elaborado utilizando conhecimentos de Inteligência Artificial para garantir eficiência e boas práticas.

---

## 🚀 Scripts Disponíveis

### 1. Cálculo de Média Escolar (`media_notas.py`)
Este script automatiza o cálculo da média aritmética e classifica o desempenho acadêmico do aluno.

* **Entrada:** Nome (String) e 3 Notas (Float).
* **Regras de Negócio:**
    * Média >= 7.0: **Aprovado**
    * 4.0 <= Média < 7.0: **Recuperação**
    * Média < 4.0: **Reprovado**

### 2. Verificador de Palíndromos (`verificador_palindromo.py`)
Script para verificar se uma palavra ou frase é a mesma quando lida de trás para frente.

* **Manipulação de String:** O código remove espaços nas extremidades (`strip`), remove espaços internos (`replace`) e ignora diferenças entre maiúsculas e minúsculas (`lower`).

---

## 📋 Códigos Fonte

### `media_notas.py`
```python
def verificar_status():
    print("--- Sistema de Avaliação Escolar ---")
    nome = input("Digite o nome do aluno: ")
    
    try:
        nota1 = float(input("Digite a primeira nota: "))
        nota2 = float(input("Digite a segunda nota: "))
        nota3 = float(input("Digite a terceira nota: "))
        
        media = (nota1 + nota2 + nota3) / 3
        
        if media >= 7.0:
            status = "APROVADO(A)"
        elif 4.0 <= media < 7.0:
            status = "em RECUPERAÇÃO"
        else:
            status = "REPROVADO(A)"
        
        print("-" * 30)
        print(f"Resultado: O aluno {nome} obteve média {media:.2f} e está {status}.")
        print("-" * 30)
    except ValueError:
        print("Erro: Insira apenas números nas notas.")

if __name__ == "__main__":
    verificar_status()
```
### `verificador_palindromo.py`

```python
def verificar_palindromo():
    print("--- Verificador de Palíndromos ---")
    entrada = input("Digite uma palavra ou frase: ").strip()
    
    # Tratamento da string
    texto_limpo = entrada.lower().replace(" ", "")
    # Inversão da string usando Slicing
    texto_invertido = texto_limpo[::-1]
    
    print(f"Versão processada: {texto_limpo}")
    print(f"Versão invertida:  {texto_invertido}")
    
    if texto_limpo == texto_invertido:
        print(f"\nA sequência '{entrada}' É um palíndromo!")
    else:
        print(f"\nA sequência '{entrada}' NÃO é um palíndromo.")

if __name__ == "__main__":
    verificar_palindromo()
```

### ⚙️ Como Executar

Certifique-se de ter o Python 3 instalado. No terminal, execute o script desejado:
```
Bash

# Para calcular médias
python media_notas.py

# Para verificar palíndromos
python verificador_palindromo.py
```

Documentação organizada para fins de estudo e portfólio.
