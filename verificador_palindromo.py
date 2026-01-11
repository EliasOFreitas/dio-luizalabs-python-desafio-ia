
def verificar_palindromo():
    print("--- Verificador de Palíndromos ---")
    
    # Recebe a string e trata espaços extras nas extremidades
    entrada = input("Digite uma palavra ou frase: ").strip()
    
    # Tratamento para comparação:
    # 1. Tudo para minúsculo
    # 2. Remove todos os espaços internos para frases palindrômicas
    texto_limpo = entrada.lower().replace(" ", "")
    
    # Inverte a string usando fatiamento (slicing)
    texto_invertido = texto_limpo[::-1]
    
    print("-" * 30)
    print(f"Original (limpo): {texto_limpo}")
    print(f"Invertido: {texto_invertido}")
    
    # Verificação
    if texto_limpo == texto_invertido:
        print(f"\nA sequência '{entrada}' É um palíndromo!")
    else:
        print(f"\nA sequência '{entrada}' NÃO é um palíndromo.")
    print("-" * 30)

if __name__ == "__main__":
    verificar_palindromo()