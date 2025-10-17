import random

# Lista principal para armazenar todos os jogos (lista composta)
lista_de_jogos = []
total_jogos_gerados = 0

print("=" * 50)
print("🎰 BEM-VINDO AO GERADOR DE PALPITES DA MEGA SENA 🎰")
print("=" * 50)
print("Este programa vai ajudá-lo a criar palpites automáticos!")
print("Cada jogo contém 6 números aleatórios entre 1 e 60.\n")


while True:
    # --- 1. Solicita a quantidade de jogos para a rodada atual ---
    while True:
        try:
            # Pede ao usuário quantos jogos ele quer gerar NESTA rodada
            pergunta = f'Quantos jogos você deseja gerar (total atual: {total_jogos_gerados})? '
            quantidade_rodada = int(input(pergunta))
            
            if quantidade_rodada >= 0:
                break
            else:
                print('A quantidade de jogos não pode ser negativa.')
        except ValueError:
            print('Entrada inválida. Por favor, digite um número inteiro.')
    
    # Se o usuário digitar 0, ele pode ter a intenção de apenas sair
    if quantidade_rodada == 0 and total_jogos_gerados > 0:
        print('\nVocê optou por não gerar mais jogos nesta rodada.')
    elif quantidade_rodada == 0:
        print('\nNenhum jogo gerado. Encerrando o programa.')
        break


    # --- 2. Gera os jogos (se a quantidade for > 0) ---
    if quantidade_rodada > 0:
        print('-' * 40)
        print(f'GERANDO {quantidade_rodada} JOGO(S):')
        
        for i in range(quantidade_rodada):
            # Gera 6 números únicos entre 1 e 60
            palpite = random.sample(range(1, 61), 6)
            palpite.sort() # Ordena para melhor visualização
            
            # Armazena na lista composta
            lista_de_jogos.append(palpite)
            
            # Atualiza o contador total de jogos
            total_jogos_gerados += 1
            
            # Exibe o jogo gerado
            # {total_jogos_gerados:03} para alinhar o número do jogo (ex: 001)
            print(f'Jogo {total_jogos_gerados:03}: {palpite}')
        
        print('-' * 40)


    # --- 3. Pergunta se o usuário quer continuar ---
    while total_jogos_gerados > 0: # Só pergunta se já houver jogos gerados
        continuar = input('Deseja criar mais jogos? (S/N): ').strip().upper()
        if continuar in 'SN':
            break
        print('Resposta inválida. Digite S para Sim ou N para Não.')
        
    if 'N' in continuar:
        break # Sai do loop principal se a resposta for "N"
    
    # Se a primeira rodada foi 0, sair
    if total_jogos_gerados == 0:
        break


# --- 4. Exibe o resultado final ---
print('\n' + '=' * 40)
print(f'PROGRAMA ENCERRADO. TOTAL DE JOGOS GERADOS: {total_jogos_gerados}')
print("OBRIGADO POR USAR NOSSO PROGRAMA")
print("\nCRIADO POR:\n Diego Teles\n Arthur Carvalho \n Diogo Maia")
print('=' * 40)

# Opcional: Mostra a lista completa (a "lista composta")
# print('\nLista composta final (todos os jogos):')
# for jogo in lista_de_jogos:
#     print(jogo)