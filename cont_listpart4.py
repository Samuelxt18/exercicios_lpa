# CONTINUAÇÃO PART 4 EXERCICIOS:

# 18 def criptografar_cesar(texto, chave):
#     chave = chave % 26
#     resultado = ""
#     for caractere in texto:
#         if 'A' <= caractere <= 'Z':
#             base = ord('A')
#             novo_ord = (ord(caractere) - base + chave) % 26 + base
#             resultado += chr(novo_ord)
#         elif 'a' <= caractere <= 'z':
#             base = ord('a')
#             novo_ord = (ord(caractere) - base + chave) % 26 + base
#             resultado += chr(novo_ord)
#         else:
#             resultado += caractere
#     return resultado

# def descriptografar_cesar(texto_cifrado, chave):
#     chave = chave % 26
#     resultado = ""
#     for caractere in texto_cifrado:
#         if 'A' <= caractere <= 'Z':
#             base = ord('A')
#             novo_ord = (ord(caractere) - base - chave) % 26 + base
#             resultado += chr(novo_ord)
#         elif 'a' <= caractere <= 'z':
#             base = ord('a')
#             novo_ord = (ord(caractere) - base - chave) % 26 + base
#             resultado += chr(novo_ord)
#         else:
#             resultado += caractere
#     return resultado

# texto_original = "A rapida raposa salta sobre o cao preguicoso. 123!"
# chave_secreta = 15

# texto_cifrado = criptografar_cesar(texto_original, chave_secreta)
# texto_descriptografado = descriptografar_cesar(texto_cifrado, chave_secreta)

# print(f"Texto Original: {texto_original}")
# print(f"Chave (k): {chave_secreta}")
# print(f"Texto Cifrado: {texto_cifrado}")
# print(f"Texto Descriptografado: {texto_descriptografado}")

# 19 from collections import Counter

# def analisar_logs(logs):
#     contagem_severidade = {}
#     mensagens_brutas = []
    
#     for linha in logs:
#         partes = linha.strip().split(';')
#         if len(partes) != 4:
#             continue
            
#         # DATA;SERVIÇO;SEVERIDADE;MENSAGEM
#         severidade = partes[2].upper()
#         mensagem = partes[3].strip()
        
#         # 1. Contagem por severidade
#         contagem_severidade[severidade] = contagem_severidade.get(severidade, 0) + 1
        
#         # 2. Coleta de mensagens
#         mensagens_brutas.append(mensagem)
        
#     # 3. Identificar 3 mensagens mais frequentes
#     contador_mensagens = Counter(mensagens_brutas)
#     top_3_mensagens = contador_mensagens.most_common(3)
    
#     return contagem_severidade, top_3_mensagens

# # --- Exemplo de Logs ---
# logs_exemplo = [
#     "2025-10-20 09:00:00;AuthService;INFO;Login bem-sucedido para o usuario X",
#     "2025-10-20 09:01:15;Database;ERROR;Conexao falhou. Tentando reconectar.",
#     "2025-10-20 09:02:30;AuthService;INFO;Logout do usuario Y",
#     "2025-10-20 09:03:05;PaymentGateway;WARNING;Tempo limite excedido no pagamento.",
#     "2025-10-20 09:04:40;Database;ERROR;Conexao falhou. Tentando reconectar.",
#     "2025-10-20 09:05:00;CacheService;DEBUG;Cache evitado para chave Z.",
#     "2025-10-20 09:06:10;PaymentGateway;WARNING;Tempo limite excedido no pagamento.",
#     "2025-10-20 09:07:00;AuthService;INFO;Login bem-sucedido para o usuario X",
#     "2025-10-20 09:08:20;Database;ERROR;Conexao falhou. Tentando reconectar.",
#     "2025-10-20 09:09:55;PaymentGateway;WARNING;Tempo limite excedido no pagamento.",
#     "2025-10-20 09:10:00;AuthService;INFO;Login bem-sucedido para o usuario X",
# ]

# severidade, top_mensagens = analisar_logs(logs_exemplo)

# print("--- Análise de Logs ---")
# print("\nContagem de Ocorrências por Severidade:")
# for sev, count in severidade.items():
#     print(f"- {sev}: {count}")
    
# print("\nTop 3 Mensagens Mais Frequentes:")
# for mensagem, contagem in top_mensagens:
#     print(f"- Contagem {contagem}: {mensagem}") 

# 20 def verificar_balanceamento(expressao):
#     pilha = []
#     mapeamento = {")": "(", "]": "[", "}": "{"}
    
#     for caractere in expressao:
#         if caractere in "([{":
#             pilha.append(caractere)
#         elif caractere in ")]}":
#             if not pilha:
#                 return False
            
#             topo = pilha.pop()
#             if mapeamento[caractere] != topo:
#                 return False
                
#     return not pilha

# # --- Exemplo de Uso ---
# expressoes_teste = [
#     "{[()]}(()", 
#     "([{}])", 
#     "((()))", 
#     "[", 
#     "{[(])}"
# ]

# print("--- Verificador de Balanceamento de Símbolos ---")
# for exp in expressoes_teste:
#     resultado = "BALANCEADO" if verificar_balanceamento(exp) else "NÃO BALANCEADO"
#     print(f"Expressão: '{exp}' -> {resultado}")

# 21 def particao(vetor, inicio, fim):
#     pivo = vetor[fim]
#     i = inicio - 1
    
#     for j in range(inicio, fim):
#         if vetor[j] <= pivo:
#             i += 1
#             vetor[i], vetor[j] = vetor[j], vetor[i]
            
#     vetor[i + 1], vetor[fim] = vetor[fim], vetor[i + 1]
#     return i + 1

# def quickselect(vetor, inicio, fim, k):
#     if inicio == fim:
#         return vetor[inicio]
        
#     indice_pivo = particao(vetor, inicio, fim)
    
#     if k == indice_pivo:
#         return vetor[indice_pivo]
#     elif k < indice_pivo:
#         return quickselect(vetor, inicio, indice_pivo - 1, k)
#     else:
#         return quickselect(vetor, indice_pivo + 1, fim, k)

# def encontrar_mediana(vetor):
#     n = len(vetor)
#     if n == 0:
#         return None
        
#     # Posição alvo (índice baseado em 0)
#     # Ex: n=5, pos 2. n=6, pos 2 e 3.
    
#     if n % 2 == 1:
#         k_impar = n // 2
#         mediana = quickselect(vetor[:], 0, n - 1, k_impar)
#         return mediana
#     else:
#         # Para vetor par, a mediana é a média dos dois elementos centrais
#         k1 = n // 2 - 1
#         k2 = n // 2
        
#         # Cria cópias para que a partição em uma chamada não afete a outra
#         vetor_copia1 = vetor[:]
#         vetor_copia2 = vetor[:]
        
#         elemento1 = quickselect(vetor_copia1, 0, n - 1, k1)
#         elemento2 = quickselect(vetor_copia2, 0, n - 1, k2)
        
#         mediana = (elemento1 + elemento2) / 2
#         return mediana

# # --- Exemplo de Uso ---
# vetor_impar = [7, 3, 1, 9, 2, 8, 4]
# vetor_par = [5, 2, 8, 1, 9, 3]

# mediana_impar = encontrar_mediana(vetor_impar)
# mediana_par = encontrar_mediana(vetor_par)

# print(f"Vetor Ímpar: {vetor_impar} (Ordenado: {sorted(vetor_impar)})")
# print(f"Mediana (Ímpar): {mediana_impar}")

# print(f"\nVetor Par: {vetor_par} (Ordenado: {sorted(vetor_par)})")
# print(f"Mediana (Par): {mediana_par}")

# 22 def busca_binaria_contagem(vetor, alvo):
#     inicio = 0
#     fim = len(vetor) - 1
#     comparacoes = 0
    
#     while inicio <= fim:
#         meio = (inicio + fim) // 2
        
#         comparacoes += 1
#         if vetor[meio] == alvo:
#             return meio, comparacoes
            
#         comparacoes += 1
#         if vetor[meio] < alvo:
#             inicio = meio + 1
#         else:
#             fim = meio - 1
            
#     return -1, comparacoes

# vetor_teste = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
# alvo_encontrado = 23
# alvo_nao_encontrado = 50

# indice_e, comps_e = busca_binaria_contagem(vetor_teste, alvo_encontrado)
# indice_n, comps_n = busca_binaria_contagem(vetor_teste, alvo_nao_encontrado)

# print(f"Vetor: {vetor_teste}")

# print("\n--- Busca de Elemento Encontrado (23) ---")
# if indice_e != -1:
#     print(f"Elemento {alvo_encontrado} encontrado no índice: {indice_e}")
# else:
#     print(f"Elemento {alvo_encontrado} não encontrado.")
# print(f"Total de Comparações: {comps_e}")

# print("\n--- Busca de Elemento Não Encontrado (50) ---")
# if indice_n != -1:
#     print(f"Elemento {alvo_nao_encontrado} encontrado no índice: {indice_n}")
# else:
#     print(f"Elemento {alvo_nao_encontrado} não encontrado.")
# print(f"Total de Comparações: {comps_n}")

# 23 def busca_binaria_contagem(vetor, alvo):
#     inicio = 0
#     fim = len(vetor) - 1
#     comparacoes = 0
    
#     while inicio <= fim:
#         meio = (inicio + fim) // 2
        
#         comparacoes += 1
#         if vetor[meio] == alvo:
#             return meio, comparacoes
            
#         comparacoes += 1
#         if vetor[meio] < alvo:
#             inicio = meio + 1
#         else:
#             fim = meio - 1
            
#     return -1, comparacoes

# vetor_teste = [2, 5, 8, 12, 16, 23, 38, 56, 72, 91]
# alvo_encontrado = 23
# alvo_nao_encontrado = 50

# indice_e, comps_e = busca_binaria_contagem(vetor_teste, alvo_encontrado)
# indice_n, comps_n = busca_binaria_contagem(vetor_teste, alvo_nao_encontrado)

# print(f"Vetor: {vetor_teste}")

# print("\n--- Busca de Elemento Encontrado (23) ---")
# if indice_e != -1:
#     print(f"Elemento {alvo_encontrado} encontrado no índice: {indice_e}")
# else:
#     print(f"Elemento {alvo_encontrado} não encontrado.")
# print(f"Total de Comparações: {comps_e}")

# print("\n--- Busca de Elemento Não Encontrado (50) ---")
# if indice_n != -1:
#     print(f"Elemento {alvo_nao_encontrado} encontrado no índice: {indice_n}")
# else:
#     print(f"Elemento {alvo_nao_encontrado} não encontrado.")
# print(f"Total de Comparações: {comps_n}")