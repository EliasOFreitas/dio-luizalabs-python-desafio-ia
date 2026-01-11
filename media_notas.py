def verificar_status():
    print("--- Sistema de Avaliação Escolar ---")
    
    # Recebendo o nome do aluno
    nome = input("Digite o nome do aluno: ")
    
    try:
        # Recebendo as 3 notas
        nota1 = float(input("Digite a primeira nota: "))
        nota2 = float(input("Digite a segunda nota: "))
        nota3 = float(input("Digite a terceira nota: "))
        
        # Cálculo da média
        media = (nota1 + nota2 + nota3) / 3
        
        # Lógica de aprovação
        if media >= 7.0:
            status = "APROVADO(A)"
        elif 4.0 <= media < 7.0:
            status = "em RECUPERAÇÃO"
        else:
            status = "REPROVADO(A)"
        
        # Saída formatada concatenando Nome, Média e Status
        print("-" * 30)
        print(f"Resultado: O aluno {nome} obteve média {media:.2f} e está {status}.")
        print("-" * 30)
        
    except ValueError:
        print("Erro: Certifique-se de digitar apenas números nas notas (use ponto em vez de vírgula).")

if __name__ == "__main__":
    verificar_status()