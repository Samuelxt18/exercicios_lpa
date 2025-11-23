# # Continuação dos exercicios! PART 3

# 5 import re

# TAMANHO_MINIMO_EMAIL = 5
# TAMANHO_TELEFONE_DDD = 10
# TAMANHO_CEP_LIMPO = 8

# def remover_nao_numeros(texto):
#     return re.sub(r'\D', '', texto)

# def validar_formulario():
#     erros = []

#     print("--- Simulação de Validação de Formulário ---")
#     print("Insira os dados a serem validados (Simulação):")

#     try:
#         EMAIL = input("E-mail: ")
#         TELEFONE = input("Telefone: ")
#         CEP = input("CEP: ")
#     except EOFError:
#         return

#     if EMAIL.find("@") == -1 or len(EMAIL) < TAMANHO_MINIMO_EMAIL:
#         erros.append("O campo E-mail está inválido. Formato esperado: user@domain.")

#     telefone_limpo = remover_nao_numeros(TELEFONE)
#     if len(telefone_limpo) < TAMANHO_TELEFONE_DDD:
#         erros.append("O campo Telefone deve conter pelo menos 10 dígitos (incluindo DDD).")

#     cep_limpo = remover_nao_numeros(CEP)
#     if len(cep_limpo) != TAMANHO_CEP_LIMPO:
#         erros.append("O campo CEP deve conter exatamente 8 dígitos numéricos.")

#     print("\n--- Relatório de Validação ---")

#     if len(erros) == 0:
#         print("SUCESSO: Todos os campos são válidos. Formulário pode ser processado.")
#     else:
#         print(f"ERRO: O formulário contém {len(erros)} campos inválidos. Verifique os erros abaixo.")
#         print("Detalhes dos Erros:")
#         for mensagem in erros:
#             print(f"- {mensagem}")

#     print("--------------------------------------------")

# validar_formulario()

# 6 def calcular_previsao_mma3(vendas):
#     mmas = []
    
#     for i in range(2, len(vendas)):
#         media = (vendas[i-2] + vendas[i-1] + vendas[i]) / 3
#         mmas.append(media)
    
#     if len(mmas) > 0:
#         previsao_proximo_periodo = mmas[-1]
#     else:
#         previsao_proximo_periodo = None
        
#     return mmas, previsao_proximo_periodo

# vendas_historicas = [100, 120, 130, 150, 180, 200, 220]

# medias_moveis, previsao_final = calcular_previsao_mma3(vendas_historicas)

# print("--- Calculadora de Demanda (Média Móvel de 3 Períodos) ---")
# print("Dados Históricos de Vendas:")
# print(vendas_historicas)
# print("---------------------------------------------------------")

# if previsao_final is not None:
#     print("Médias Móveis Calculadas (MMA-3):")
    
#     for i in range(len(medias_moveis)):
#         periodo = i + 3
#         print(f"Período {periodo}: {medias_moveis[i]:.2f}")
    
#     print("---------------------------------------------------------")
#     print(f"Previsão de Demanda para o Próximo Período: {previsao_final:.2f}")
# else:
#     print("ERRO: São necessários pelo menos 3 períodos para calcular a MMA-3.")

# print("---------------------------------------------------------")

# 7 def analisar_funil(visitas, leads, vendas):
#     if visitas <= 0:
#         print("Erro: O número de visitas deve ser maior que zero.")
#         return

#     conversao_v_l = (leads / visitas) * 100
#     perda_v_l = visitas - leads
#     perda_percentual_v_l = (perda_v_l / visitas) * 100

#     conversao_l_v = (vendas / leads) * 100 if leads > 0 else 0
#     perda_l_v = leads - vendas
#     perda_percentual_l_v = (perda_l_v / leads) * 100 if leads > 0 else 0

#     conversao_total = (vendas / visitas) * 100

#     estagios = [
#         {"nome": "Visitas -> Leads", "perda_percentual": perda_percentual_v_l},
#         {"nome": "Leads -> Vendas", "perda_percentual": perda_percentual_l_v}
#     ]

#     maior_perda = max(estagios, key=lambda x: x["perda_percentual"])

#     print("--- Análise de Funil de Vendas ---")
#     print(f"Visitas: {visitas}")
#     print(f"Leads: {leads}")
#     print(f"Vendas: {vendas}")
#     print("-----------------------------------")
#     print("Taxas de Conversão:")
#     print(f"Visitas -> Leads: {conversao_v_l:.2f}%")
#     print(f"Leads -> Vendas: {conversao_l_v:.2f}%")
#     print(f"Conversão Total (Visitas -> Vendas): {conversao_total:.2f}%")
#     print("-----------------------------------")
#     print("Perdas Percentuais:")
#     print(f"Visitas -> Leads: {perda_percentual_v_l:.2f}%")
#     print(f"Leads -> Vendas: {perda_percentual_l_v:.2f}%")
#     print("-----------------------------------")
#     print("Estágio com Maior Perda Percentual:")
#     print(f"Estágio: {maior_perda['nome']}")
#     print(f"Perda: {maior_perda['perda_percentual']:.2f}%")
#     print("-----------------------------------")

# visitas_funil = 5000
# leads_funil = 500
# vendas_funil = 10

# analisar_funil(visitas_funil, leads_funil, vendas_funil)

# 8 from datetime import date, timedelta
# from typing import List

# def contar_dias_letivos(data_inicial_str, data_final_str, feriados_fixos):
#     data_inicial = date(*map(int, data_inicial_str.split('-')))
#     data_final = date(*map(int, data_final_str.split('-')))

#     dias_letivos = 0
#     delta = timedelta(days=1)
#     data_atual = data_inicial

#     feriados_set = set(feriados_fixos)

#     while data_atual <= data_final:
#         dia_da_semana = data_atual.weekday()
#         if dia_da_semana < 5:
#             data_mes_str = data_atual.strftime("%d/%m")
#             if data_mes_str not in feriados_set:
#                 dias_letivos += 1

#         data_atual += delta

#     return dias_letivos

# data_inicio = "2025-01-01"
# data_fim = "2025-01-31"

# feriados = [
#     "01/01",
#     "25/01"
# ]

# total_dias_letivos = contar_dias_letivos(data_inicio, data_fim, feriados)

# print("--- Calculadora de Dias Letivos ---")
# print(f"Intervalo de Datas: {data_inicio} a {data_fim}")
# print(f"Feriados Fixos Excluídos: {feriados}")
# print("-----------------------------------")
# print(f"Total de Dias Letivos (Excluindo fins de semana e feriados): {total_dias_letivos}")
# print("-----------------------------------")

# 9 import math

# def calcular_estatisticas(consumos):
#     if not consumos:
#         return 0, 0
    
#     n = len(consumos)
#     media = sum(consumos) / n
    
#     soma_quadrados_diferencas = 0
#     for consumo in consumos:
#         soma_quadrados_diferencas += (consumo - media) ** 2
        
#     desvio_padrao = math.sqrt(soma_quadrados_diferencas / n)
    
#     return media, desvio_padrao

# def gerar_boletim(dados_medidores):
#     consumos = []
    
#     for medidor in dados_medidores:
#         consumo = medidor['leitura_atual'] - medidor['leitura_anterior']
#         medidor['consumo'] = consumo
#         consumos.append(consumo)
        
#     media, desvio_padrao = calcular_estatisticas(consumos)
    
#     limite_anomalia = media + (2 * desvio_padrao)
    
#     print("--- BOLETIM DE ENERGIA E ANÁLISE DE ANOMALIAS ---")
#     print(f"Média de Consumo (μ): {media:.2f}")
#     print(f"Desvio Padrão (σ): {desvio_padrao:.2f}")
#     print(f"Limite de Anomalia (μ + 2σ): {limite_anomalia:.2f}\n")
#     print(f"{'ID':<10}{'Consumo':<10}{'Status':<25}")
#     print("-" * 45)
    
#     boletim = []
    
#     for medidor in dados_medidores:
#         status = "Normal"
#         if medidor['consumo'] > limite_anomalia:
#             status = "!!! ANOMALIA (Acima de 2σ) !!!"
            
#         boletim.append({
#             'id': medidor['id'],
#             'consumo': medidor['consumo'],
#             'status': status
#         })
        
#         print(f"{medidor['id']:<10}{medidor['consumo']:<10}{status:<25}")

#     print("-" * 45)
#     return boletim

# dados_exemplo = [
#     {'id': 'M001', 'leitura_anterior': 1000, 'leitura_atual': 1100},  # Consumo 100
#     {'id': 'M002', 'leitura_anterior': 500, 'leitura_atual': 610},   # Consumo 110
#     {'id': 'M003', 'leitura_anterior': 2000, 'leitura_atual': 2090}, # Consumo 90
#     {'id': 'M004', 'leitura_anterior': 300, 'leitura_atual': 395},   # Consumo 95
#     {'id': 'M005', 'leitura_anterior': 800, 'leitura_atual': 1050},  # Consumo 250 (Anomalia esperada)
#     {'id': 'M006', 'leitura_anterior': 1500, 'leitura_atual': 1615}, # Consumo 115
#     {'id': 'M007', 'leitura_anterior': 100, 'leitura_atual': 200}    # Consumo 100
# ]

# gerar_boletim(dados_exemplo) 

# 10 def calcular_frete_multimodal(trechos, peso_kg, distancia_km):
#     CUSTOS_BASE_MODAL = {
#         'rodoviario': 150.00,
#         'ferroviario': 200.00,
#         'aereo': 350.00,
#         'maritimo': 180.00,
#     }
#     LIMITE_PESO_KG = 30
#     CUSTO_ADICIONAL_POR_KG = 5.00
#     LIMITE_DISTANCIA_KM = 800
#     DESCONTO_LONGAS_DISTANCIAS = 0.10
    
#     custo_base = 0.0
#     for modal in trechos:
#         modal_lower = modal.lower()
#         if modal_lower in CUSTOS_BASE_MODAL:
#             custo_base += CUSTOS_BASE_MODAL[modal_lower]
#         else:
#             print(f"Aviso: Modal '{modal}' não reconhecido. Custo 0 aplicado para este trecho.")
    
#     custo_total = custo_base
    
#     print("--- Detalhes do Cálculo ---")
#     print(f"1. Custo Base (soma dos trechos): R$ {custo_base:.2f}")

#     adicional_peso = 0.0
#     if peso_kg > LIMITE_PESO_KG:
#         excesso_peso = peso_kg - LIMITE_PESO_KG
#         adicional_peso = excesso_peso * CUSTO_ADICIONAL_POR_KG
#         custo_total += adicional_peso
#         print(f"2. Adicional por Peso ({excesso_peso:.1f} kg excedentes): + R$ {adicional_peso:.2f}")
    
#     desconto_distancia = 0.0
#     if distancia_km > LIMITE_DISTANCIA_KM:
#         desconto_distancia = custo_total * DESCONTO_LONGAS_DISTANCIAS
#         custo_total -= desconto_distancia
#         print(f"3. Desconto por Distância ({distancia_km} km): - R$ {desconto_distancia:.2f}")

#     print("---------------------------")
#     print(f"CUSTO FINAL DO FRETE: R$ {custo_total:.2f}")
#     print("---------------------------")
    
#     return custo_total

# print("CÁLCULO 1: Longa Distância e Peso Excedente")
# trechos_1 = ['rodoviario', 'aereo', 'rodoviario']
# peso_1 = 50.0
# distancia_1 = 1200
# custo_1 = calcular_frete_multimodal(trechos_1, peso_1, distancia_1)

# print("\n" + "="*40 + "\n")

# print("CÁLCULO 2: Curta Distância e Peso Normal")
# trechos_2 = ['ferroviario', 'rodoviario']
# peso_2 = 15.0
# distancia_2 = 400
# custo_2 = calcular_frete_multimodal(trechos_2, peso_2, distancia_2)

# 11 class Elevator:
#     def __init__(self, floors=10):
#         self.current_floor = 1
#         self.direction = 1  # 1 for up, -1 for down, 0 for idle
#         self.requests = set()
#         self.max_floor = floors

#     def add_request(self, floor):
#         if 1 <= floor <= self.max_floor:
#             self.requests.add(floor)
#             print(f"Chamada adicionada para o andar {floor}.")
#         else:
#             print(f"Andar {floor} inválido. Deve estar entre 1 e {self.max_floor}.")

#     def _get_next_stop(self):
        
#         # 1. Priorizar pedidos na direção atual
#         current_direction_requests = {f for f in self.requests if (f - self.current_floor) * self.direction > 0}
        
#         if current_direction_requests:
#             if self.direction == 1: # Subindo
#                 return min(current_direction_requests)
#             else: # Descendo
#                 return max(current_direction_requests)

#         # 2. Se não houver pedidos na direção atual, mudar de direção (fim da varredura)
#         if self.requests:
#             self.direction *= -1
#             print(f"Invertendo direção para {'cima' if self.direction == 1 else 'baixo'}.")
            
#             # Recalcular pedidos na nova direção
#             new_direction_requests = {f for f in self.requests if (f - self.current_floor) * self.direction > 0}
#             if new_direction_requests:
#                 if self.direction == 1:
#                     return min(new_direction_requests)
#                 else:
#                     return max(new_direction_requests)
#             else:
#                 # Se ainda houver pedidos, mas eles estão todos no andar atual (o que é improvável neste ponto), 
#                 # apenas pegue o mais próximo.
#                 return min(self.requests, key=lambda f: abs(f - self.current_floor))


#         # 3. Elevador ocioso (sem pedidos)
#         self.direction = 0
#         return None

#     def move(self):
#         if not self.requests and self.direction == 0:
#             print("Elevador ocioso. Sem chamadas pendentes.")
#             return

#         next_stop = self._get_next_stop()

#         if next_stop is not None:
#             distance = abs(next_stop - self.current_floor)
#             print(f"Movendo de {self.current_floor} para {next_stop} ({distance} andares). Direção: {'Subindo' if self.direction == 1 else 'Descendo'}.")
            
#             # Mover para o andar
#             self.current_floor = next_stop
#             self.requests.remove(next_stop)
#             print(f"Chegou ao andar {self.current_floor}. Chamada atendida.")

#         else:
#             self.direction = 0
#             print("Elevador parou, todas as chamadas foram atendidas.")


# # --- Simulação ---
# elevator = Elevator(floors=10)

# # Adicionar chamadas
# elevator.add_request(5)
# elevator.add_request(2)
# elevator.add_request(8)
# elevator.add_request(10)
# elevator.add_request(3)

# print("\n--- Início do Despacho ---")

# # Ciclo de despacho
# for i in range(10):
#     print(f"\nPasso {i+1}. Andar atual: {elevator.current_floor}. Pedidos pendentes: {sorted(list(elevator.requests))}")
#     if not elevator.requests and elevator.direction == 0:
#         break
#     elevator.move()

# print("\n--- Fim da Simulação ---")

# 12 def selecionar_fornecedor(precos, prazos):
    
#     if not precos or not prazos or len(precos) != len(prazos):
#         return None, "Vetores de preços e prazos inválidos ou de tamanhos diferentes."

#     preco_min = min(precos)
#     prazo_min = min(prazos)
    
#     escores = []
    
#     for preco, prazo in zip(precos, prazos):
#         # Evitar divisão por zero, embora em contextos reais preços e prazos sejam geralmente > 0
#         if preco == 0 or prazo == 0:
#             escores.append(0)
#             continue
            
#         # Cálculo do escore conforme a fórmula: 0.7*(preço_min/preço) + 0.3*(prazo_min/prazo)
#         escore_preco = preco_min / preco
#         escore_prazo = prazo_min / prazo
        
#         escore_final = 0.7 * escore_preco + 0.3 * escore_prazo
#         escores.append(escore_final)
        
#     melhor_escore = max(escores)
#     melhor_indice = escores.index(melhor_escore)
    
#     return melhor_indice, melhor_escore


# # --- Exemplo de Uso ---
# # Proposta 1: Preço 100, Prazo 10
# # Proposta 2: Preço 120, Prazo 5 (Prazo Mínimo)
# # Proposta 3: Preço 90 (Preço Mínimo), Prazo 12
# # Proposta 4: Preço 110, Prazo 8

# precos_propostas = [100, 120, 90, 110]
# prazos_propostas = [10, 5, 12, 8]

# indice_vencedor, escore_vencedor = selecionar_fornecedor(precos_propostas, prazos_propostas)

# if indice_vencedor is not None:
#     print(f"Preços: {precos_propostas}")
#     print(f"Prazos: {prazos_propostas}")
#     print("\n--- Resultados ---")
#     print(f"O preço mínimo é: {min(precos_propostas)}")
#     print(f"O prazo mínimo é: {min(prazos_propostas)}")
    
#     print(f"\nA melhor proposta é a Proposta {indice_vencedor + 1} (Índice {indice_vencedor}).")
#     print(f"Preço: {precos_propostas[indice_vencedor]}, Prazo: {prazos_propostas[indice_vencedor]}, Escore: {escore_vencedor:.4f}")
# else:
#     print(escore_vencedor)

