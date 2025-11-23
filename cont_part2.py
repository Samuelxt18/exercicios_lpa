CONTINUADE PARTE 2 EXERCICIOS 

13 def classificar_prioridade_ticket(texto_ticket, impacto_informado):
    palavras_chave_alta = ['parado', 'erro fatal', 'crash', 'indisponível', 'não funciona', 'bloqueado', 'urgente']
    palavras_chave_media = ['lento', 'demorado', 'inconsistente', 'acesso negado', 'não abre', 'problema']
    
    pesos_impacto = {1: 1, 2: 2, 3: 4, 4: 6, 5: 8}
    
    peso_total = 0
    
    texto_normalizado = texto_ticket.lower()
    
    for palavra in palavras_chave_alta:
        if palavra in texto_normalizado:
            peso_total += 5
            
    for palavra in palavras_chave_media:
        if palavra in texto_normalizado:
            peso_total += 2
            
    if 1 <= impacto_informado <= 5:
        peso_total += pesos_impacto.get(impacto_informado, 0)
    
    if peso_total >= 8:
        prioridade = "ALTA"
    elif peso_total >= 4:
        prioridade = "MÉDIA"
    else:
        prioridade = "BAIXA"
        
    return prioridade, peso_total

ticket1 = "O sistema principal está completamente PARADO e ninguém consegue logar. CRASH total."
impacto1 = 5 
priori1, peso1 = classificar_prioridade_ticket(ticket1, impacto1)

ticket2 = "O relatório está muito LENTO para carregar, leva 5 minutos, mas ainda funciona."
impacto2 = 3
priori2, peso2 = classificar_prioridade_ticket(ticket2, impacto2)

ticket3 = "Gostaria de solicitar uma pequena alteração no layout da tela de cadastro."
impacto3 = 1
priori3, peso3 = classificar_prioridade_ticket(ticket3, impacto3)

print(f"Ticket 1 - Prioridade: {priori1}, Peso: {peso1}")
print(f"Ticket 2 - Prioridade: {priori2}, Peso: {peso2}")
print(f"Ticket 3 - Prioridade: {priori3}, Peso: {peso3}")

14 class LCG:
    def __init__(self, seed):
        self.state = seed
        self.a = 1664525
        self.c = 1013904223
        self.m = 2**32

    def next_int(self):
        self.state = (self.a * self.state + self.c) % self.m
        return self.state

    def next_float(self):
        return self.next_int() / self.m

def gerar_dados_mock(num_registros):
    dados = []
    for i in range(num_registros):
        registro = {
            "id": i + 1,
            "nome": f"Item_{i + 1}",
            "valor": 100 + i,
            "data_criacao": "2024-01-01"
        }
        if i % 7 == 0:
            registro["valor"] = None
        if i % 13 == 0:
            registro["nome"] = None
        dados.append(registro)
    return dados

def verificar_integridade(dados):
    tamanho_total = len(dados)
    amostra_necessaria = max(1, int(tamanho_total * 0.10))
    registros_amostrados = []
    
    gerador = LCG(12345)
    
    indices_disponiveis = list(range(tamanho_total))
    
    while len(registros_amostrados) < amostra_necessaria and indices_disponiveis:
        rand_float = gerador.next_float()
        indice_selecionado = int(rand_float * len(indices_disponiveis))
        
        indice_real = indices_disponiveis.pop(indice_selecionado)
        registros_amostrados.append(dados[indice_real])

    contagem_nulos = 0
    for registro in registros_amostrados:
        tem_nulo = False
        for valor in registro.values():
            if valor is None:
                tem_nulo = True
                break
        if tem_nulo:
            contagem_nulos += 1

    print(f"Total de registros: {tamanho_total}")
    print(f"Amostra selecionada (10%): {len(registros_amostrados)}")
    print(f"Registros amostrados com campos nulos: {contagem_nulos}")
    
    return contagem_nulos

NUM_REGISTROS = 500
dados_simulados = gerar_dados_mock(NUM_REGISTROS)
verificar_integridade(dados_simulados)

15 def alocar_turmas(turmas, salas):
    
    turmas_ordenadas = sorted(turmas, key=lambda x: x['tamanho'], reverse=True)
    salas_disponiveis = sorted(salas, key=lambda x: x['capacidade'])
    
    alocacoes = {}
    
    for turma in turmas_ordenadas:
        tamanho_turma = turma['tamanho']
        turma_id = turma['id']
        
        sala_encontrada = None
        indice_sala = -1
        
        for i, sala in enumerate(salas_disponiveis):
            if sala['capacidade'] >= tamanho_turma:
                sala_encontrada = sala
                indice_sala = i
                break
        
        if sala_encontrada:
            alocacoes[turma_id] = {
                'sala_id': sala_encontrada['id'],
                'tamanho_turma': tamanho_turma,
                'capacidade_sala': sala_encontrada['capacidade'],
                'ociosidade': sala_encontrada['capacidade'] - tamanho_turma
            }
            salas_disponiveis.pop(indice_sala)
    
    return alocacoes, turmas_ordenadas, salas

turmas_exemplo = [
    {'id': 'A', 'tamanho': 35},
    {'id': 'B', 'tamanho': 50},
    {'id': 'C', 'tamanho': 15},
    {'id': 'D', 'tamanho': 28},
    {'id': 'E', 'tamanho': 42}
]

salas_exemplo = [
    {'id': 101, 'capacidade': 50},
    {'id': 102, 'capacidade': 25},
    {'id': 103, 'capacidade': 40},
    {'id': 104, 'capacidade': 60},
    {'id': 105, 'capacidade': 30}
]

alocacoes_finais, turmas_ord, salas_orig = alocar_turmas(turmas_exemplo, salas_exemplo)

print("--- Alocação de Turmas (Algoritmo Ganancioso) ---")
print("Turmas ordenadas por tamanho (Descendente):")
for t in turmas_ord:
    print(f"  Turma {t['id']}: {t['tamanho']} alunos")

print("\nResultados da Alocação:")
ociosidade_total = 0
turmas_alocadas = set(alocacoes_finais.keys())

for turma_id, dados in alocacoes_finais.items():
    print(f"  Turma {turma_id} ({dados['tamanho_turma']} alunos) alocada na Sala {dados['sala_id']} (Capacidade: {dados['capacidade_sala']}, Ociosidade: {dados['ociosidade']})")
    ociosidade_total += dados['ociosidade']

turmas_nao_alocadas = [t['id'] for t in turmas_ord if t['id'] not in turmas_alocadas]
if turmas_nao_alocadas:
    print(f"\nTurmas não alocadas: {', '.join(turmas_nao_alocadas)}")
else:
    print("\nTodas as turmas foram alocadas.")

print(f"\nOciosidade Total Minimada: {ociosidade_total}")

16 import random

class CallCenter:
    def __init__(self, max_service_rate_per_min, max_time_minutes):
        self.rate = max_service_rate_per_min
        self.max_time = max_time_minutes
        self.priority_queue = []
        self.normal_queue = []
        self.completed_calls = []
        self.call_id_counter = 0

    def _generate_arrivals(self, current_minute):
        num_new_priority = random.randint(0, 1)
        num_new_normal = random.randint(0, 3)

        for _ in range(num_new_priority):
            self.call_id_counter += 1
            self.priority_queue.append({'id': self.call_id_counter, 'arrival': current_minute, 'type': 'PRIORITY'})

        for _ in range(num_new_normal):
            self.call_id_counter += 1
            self.normal_queue.append({'id': self.call_id_counter, 'arrival': current_minute, 'type': 'NORMAL'})

    def _service_calls(self, current_minute):
        service_slots_available = self.rate
        
        while service_slots_available > 0 and self.priority_queue:
            call = self.priority_queue.pop(0)
            wait_time = current_minute - call['arrival']
            call['wait'] = wait_time
            self.completed_calls.append(call)
            service_slots_available -= 1
        
        while service_slots_available > 0 and self.normal_queue:
            call = self.normal_queue.pop(0)
            wait_time = current_minute - call['arrival']
            call['wait'] = wait_time
            self.completed_calls.append(call)
            service_slots_available -= 1

    def simulate(self):
        for t in range(1, self.max_time + 1):
            self._generate_arrivals(t)
            self._service_calls(t)

    def report_results(self):
        priority_waits = [c['wait'] for c in self.completed_calls if c['type'] == 'PRIORITY']
        normal_waits = [c['wait'] for c in self.completed_calls if c['type'] == 'NORMAL']
        
        avg_priority_wait = sum(priority_waits) / len(priority_waits) if priority_waits else 0
        avg_normal_wait = sum(normal_waits) / len(normal_waits) if normal_waits else 0
        
        total_handled = len(self.completed_calls)
        total_priority_handled = len(priority_waits)
        total_normal_handled = len(normal_waits)
        
        print(f"Chamadas Totais Atendidas: {total_handled}")
        print(f"Chamadas Prioritárias Atendidas: {total_priority_handled}")
        print(f"Chamadas Comuns Atendidas: {total_normal_handled}")
        print(f"Tempo Médio de Espera (Prioritária): {avg_priority_wait:.2f} minutos")
        print(f"Tempo Médio de Espera (Comum): {avg_normal_wait:.2f} minutos")


RATE = 3
TIME = 120

center = CallCenter(RATE, TIME)
center.simulate()
center.report_results()

17 def comprimir_rle(dado):
    if not dado:
        return ""
    
    resultado = ""
    i = 0
    n = len(dado)
    
    while i < n:
        contador = 1
        caractere = dado[i]
        j = i + 1
        
        while j < n and dado[j] == caractere:
            contador += 1
            j += 1
        
        resultado += str(contador) + caractere
        i = j
        
    return resultado

def descomprimir_rle(dado_comprimido):
    if not dado_comprimido:
        return ""
        
    resultado = ""
    i = 0
    n = len(dado_comprimido)
    
    while i < n:
        contador_str = ""
        
        while i < n and dado_comprimido[i].isdigit():
            contador_str += dado_comprimido[i]
            i += 1
            
        if not contador_str:
            return "ERRO: Formato de compressão inválido"
            
        contador = int(contador_str)
        
        if i < n:
            caractere = dado_comprimido[i]
            resultado += caractere * contador
            i += 1
        else:
            return "ERRO: Formato de compressão incompleto"
            
    return resultado

# --- Exemplo de Uso ---
dados_originais = "AAAAAAAAABBBBCDDDDDDDEE"
dados_comprimidos = comprimir_rle(dados_originais)
dados_descomprimidos = descomprimir_rle(dados_comprimidos)

print(f"Original: {dados_originais}")
print(f"Comprimido: {dados_comprimidos}")
print(f"Descomprimido: {dados_descomprimidos}")

dados_curto = "AAB"
comprimido_curto = comprimir_rle(dados_curto)
descomprimido_curto = descomprimir_rle(comprimido_curto)

print(f"\nOriginal (curto): {dados_curto}")
print(f"Comprimido (curto): {comprimido_curto}")
print(f"Descomprimido (curto): {descomprimido_curto}")

dados_longo = "10A3B1C5D"
descomprimido_longo = descomprimir_rle(dados_longo)
print(f"\nComprimido (longo): {dados_longo}")
print(f"Descomprimido (longo): {descomprimido_longo}")

