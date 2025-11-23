# # CONTINUAÇÃO FINAL PART 6 !

# def selecionar_tarefas(tarefas):
#     def parse_tempo(tempo_str):
#         h, m = map(int, tempo_str.split(':'))
#         return h * 60 + m
    
#     tarefas_minutos = []
#     for inicio, fim in tarefas:
#         tarefas_minutos.append((parse_tempo(inicio), parse_tempo(fim)))
        
#     tarefas_minutos.sort(key=lambda x: x[1])
    
#     tarefas_selecionadas = []
#     ultimo_termino = -1
    
#     for inicio, fim in tarefas_minutos:
#         if inicio >= ultimo_termino:
#             tarefas_selecionadas.append((inicio, fim))
#             ultimo_termino = fim
            
#     tarefas_originais = []
#     for inicio_min, fim_min in tarefas_selecionadas:
#         def format_tempo(minutos):
#             h = minutos // 60
#             m = minutos % 60
#             return f"{h:02d}:{m:02d}"
#         tarefas_originais.append((format_tempo(inicio_min), format_tempo(fim_min)))

#     return tarefas_originais

# # --- Exemplo de Uso ---

# tarefas_exemplo = [
#     ("09:00", "10:30"), # 1. Conflita com a 2
#     ("10:00", "11:00"), # 2. Conflita com a 1 e 3
#     ("10:30", "12:00"), # 3. Inicia no final da 1
#     ("11:30", "12:30"), # 4. Conflita com a 3
#     ("12:00", "13:00"), # 5. Inicia no final da 3
#     ("13:00", "14:00")  # 6. Inicia no final da 5
# ]

# resultado = selecionar_tarefas(tarefas_exemplo)

# print(f"Tarefas de entrada (Início, Fim): {tarefas_exemplo}")
# print(f"Máximo de tarefas não sobrepostas: {resultado}")

# 30 
# def imprimir_tabela_formatada(texto_csv):
#     linhas = [linha.strip() for linha in texto_csv.split('\n') if linha.strip()]
    
#     dados = []
#     for linha in linhas:
#         dados.append(linha.split(';'))
    
#     if not dados:
#         return
    
#     num_colunas = len(dados[0])
#     larguras = [0] * num_colunas
    
#     for linha in dados:
#         if len(linha) != num_colunas:
#             continue
#         for i in range(num_colunas):
#             largura_atual = len(linha[i])
#             if largura_atual > larguras[i]:
#                 larguras[i] = largura_atual
    
#     for linha in dados:
#         if len(linha) != num_colunas:
#             continue
#         linha_formatada = ""
#         for i in range(num_colunas):
#             coluna = linha[i]
#             largura = larguras[i]
            
#             formato = f"{{:<{largura}}}"
            
#             linha_formatada += formato.format(coluna)
#             if i < num_colunas - 1:
#                 linha_formatada += "  "
#         print(linha_formatada)

# # --- Exemplo de Uso ---

# csv_data = """
# Nome;Idade;Cidade;Salario
# Alice;30;Sao Paulo;5000.00
# Bob;25;Rio de Janeiro;3500.50
# Carlos;45;Belo Horizonte;12000.00
# """

# print("--- Tabela CSV Original: ---")
# print(csv_data)
# print("--- Saída Formatada: ---")

# imprimir_tabela_formatada(csv_data)


#acabou :)