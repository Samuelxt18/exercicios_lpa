
listas de exercios lpa unip: PRIMEIRA PART

_________________________________________________

1 Um algoritmo é uma sequência finita e clara de passos que resolve um problema, transformando dados de entrada em uma saída. É essencialmente o plano lógico do programa 
garantindo a correçao , otimização e eficiencia e a documentação.

2 ALGORITMO Ola_Mundo

// Algoritmo que exibe uma mensagem simples na tela.

INICIO
// Comando para exibir a string (mensagem)
ESCREVA "Olá, mundo da programação!"
FIM_ALGORITMO

3 Fluxograma: Cálculo da Média entre Dois Números:

Símbolo

Ação

Descrição

Oval (Início/Fim)

INÍCIO / FIM

Marca o começo e o fim do algoritmo.

Paralelogramo

LER N1, LER N2

Entrada de Dados: Recebe os dois números do usuário.

Retângulo

MÉDIA $\leftarrow$ (N1 + N2) / 2

Processamento: Realiza o cálculo da soma e divisão.

Paralelogramo

ESCREVER MÉDIA

Saída de Dados: Exibe o resultado da média calculada.

4 // 2. Exibição dos Valores na Tela (SAÍDA)
ESCREVA "--- Demonstração de Tipos de Variáveis ---"

// Exibição da variável Inteira
ESCREVA "A idade é (INTEIRO): ", idade

// Exibição da variável Real
ESCREVA "O salário é (REAL): ", salario

// Exibição da variável Lógica
ESCREVA "O status ATIVO é (LOGICO): ", ativo

// Exibição da variável Caractere
ESCREVA "A letra inicial é (CARACTERE): ", inicial

5  Ler dois números inteiros (N1 e N2) e calcular a soma, subtração,
# multiplicação e divisão entre eles.

# 1. Entrada de Dados
print("--- Calculadora de Operações Básicas ---")
try:
    # A função input() lê a entrada como string, então usamos int() para converter para inteiro.
    n1 = int(input("Digite o primeiro número inteiro (N1): "))
    n2 = int(input("Digite o segundo número inteiro (N2): "))
except ValueError:
    print("\nERRO: Certifique-se de digitar números inteiros válidos.")
    exit() # Encerra o programa se a entrada não for um inteiro

# 2. Processamento (Cálculos)
soma = n1 + n2
subtracao = n1 - n2
multiplicacao = n1 * n2

# 3. Saída de Dados
print("----------------------------------------")
print("RESULTADOS DAS OPERAÇÕES:")
print(f"Soma ({n1} + {n2}): {soma}")
print(f"Subtração ({n1} - {n2}): {subtracao}")
print(f"Multiplicação ({n1} * {n2}): {multiplicacao}")

# 4. Verificação para evitar Divisão por Zero
if n2 != 0:
    # O Python usa a divisão de ponto flutuante (/) por padrão, resultando em REAL.
    divisao = n1 / n2
    print(f"Divisão ({n1} / {n2}): {divisao}")
else:
    print(f"Divisão ({n1} / {n2}): Impossível dividir por zero!")

print("----------------------------------------")

6  Ler o valor do raio de um círculo, calcular sua área (A = PI * R^2) e exibir o resultado.

def calcular_area_circulo():
    """Lê o raio de um círculo, calcula a área e exibe o resultado."""

    print("--- Calculadora de Área de Círculo ---")
    
    # 1. Entrada de Dados
    try:
        # Pede o raio. Usa float() para aceitar números decimais (REAL).
        raio = float(input("Digite o valor do raio do círculo: "))
        
        # Verifica se o raio é positivo, já que um raio negativo não é fisicamente válido.
        if raio < 0:
            print("ERRO: O raio deve ser um valor não negativo.")
            return

    except ValueError:
        print("ERRO: Entrada inválida. Por favor, digite um número.")
        return

    # 2. Processamento
    # O Python usa math.pi para o valor de Pi e o operador ** para potenciação (Raio^2).
    pi_valor = math.pi
    area = pi_valor * (raio ** 2)

    # 3. Saída de Dados
    print("----------------------------------------")
    print(f"Valor de PI utilizado: {pi_valor:.5f}")
    print(f"O raio informado foi: {raio}")
    print(f"A área do círculo é: {area:.2f}")
    print("----------------------------------------")

# Chama a função para executar o algoritmo
calcular_area_circulo()

7  Ler as notas de duas provas (P1 e P2), calcular a média aritmética e exibir o resultado.

def calcular_media_aluno():
    """Lê as notas de duas provas e calcula a média final."""

    print("--- Calculadora de Média Final do Aluno ---")
    
    # 1. Entrada de Dados e Tratamento de Erro
    try:
        # Lê a nota da primeira prova (P1), aceitando valores reais (decimais).
        nota1 = float(input("Digite a nota da primeira prova (P1): "))
        
        # Lê a nota da segunda prova (P2), aceitando valores reais.
        nota2 = float(input("Digite a nota da segunda prova (P2): "))
        
        # Validação: Garante que as notas estão em uma faixa razoável (ex: 0 a 10)
        # Ajuste a faixa conforme o sistema de notas da instituição.
        if not (0 <= nota1 <= 10) or not (0 <= nota2 <= 10):
            print("\nAVISO: As notas devem estar entre 0 e 10. Calculando mesmo assim.")

    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite apenas números para as notas.")
        return # Encerra a função em caso de erro

    # 2. Processamento (Cálculo da Média Aritmética)
    # Fórmula: Média = (Nota1 + Nota2) / 2
    media_final = (nota1 + nota2) / 2

    # 3. Saída de Dados
    print("\n----------------------------------------")
    print(f"Nota da Prova 1 (P1): {nota1:.2f}")
    print(f"Nota da Prova 2 (P2): {nota2:.2f}")
    print(f"A Média Final do aluno é: {media_final:.2f}")
    print("----------------------------------------")
    
    # Opcional: Condição de Aprovação (Assumindo média 7)
    if media_final >= 7.0:
        print("SITUAÇÃO: ALUNO APROVADO!")
    elif media_final >= 5.0:
        print("SITUAÇÃO: ALUNO EM RECUPERAÇÃO.")
    else:
        print("SITUAÇÃO: ALUNO REPROVADO.")

# Executa o algoritmo
calcular_media_aluno()

8  Calcular a distância percorrida e o consumo de combustível
# com base no tempo gasto e na velocidade média.

RENDIMENTO_KM_POR_LITRO = 12.0 # Constante: O carro faz 12 km/l

def calcular_viagem():
    """
    Lê o tempo gasto e a velocidade média, calcula distância e consumo,
    e exibe os resultados.
    """
    
    print("--- Calculadora de Distância e Consumo de Viagem ---")
    
    # 1. Entrada de Dados e Tratamento de Erro
    try:
        # Lê o tempo gasto em horas (pode ser decimal, por isso usamos float)
        tempo_gasto = float(input("Digite o tempo gasto na viagem (em horas): "))
        
        # Lê a velocidade média em km/h
        velocidade_media = float(input("Digite a velocidade média (em km/h): "))
        
        if tempo_gasto < 0 or velocidade_media < 0:
            print("\nERRO: O tempo e a velocidade devem ser valores positivos.")
            return

    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite apenas números válidos (reais ou inteiros).")
        # sys.exit() é mais apropriado em ambientes de execução de script, mas return serve em funções.
        return 

    # 2. Processamento
    
    # Cálculo da Distância (Distância = Tempo * Velocidade)
    distancia_percorrida = tempo_gasto * velocidade_media
    
    # Cálculo do Consumo de Combustível (Consumo = Distância / Rendimento)
    litros_consumidos = distancia_percorrida / RENDIMENTO_KM_POR_LITRO

    # 3. Saída de Dados
    print("\n----------------------------------------")
    print("RESUMO DA VIAGEM:")
    print(f"Tempo Gasto: {tempo_gasto:.2f} horas")
    print(f"Velocidade Média: {velocidade_media:.2f} km/h")
    print(f"Rendimento do Carro: {RENDIMENTO_KM_POR_LITRO} km/l")
    print("----------------------------------------")
    
    print(f"Distância Percorrida: {distancia_percorrida:.2f} km")
    print(f"Litros de Combustível Consumidos: {litros_consumidos:.2f} L")
    print("----------------------------------------")

# Executa o algoritmo
calcular_viagem()

9  Ler um número e determinar se ele é positivo, negativo ou zero.

def classificar_numero():
    """Lê um número e informa se ele é positivo, negativo ou zero."""

    print("--- Classificador de Número ---")
    
    # 1. Entrada de Dados e Tratamento de Erro
    try:
        # Lê o número. Usamos float() para aceitar números reais (decimais) e inteiros.
        numero = float(input("Digite um número (positivo, negativo ou zero): "))
        
    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite apenas um número válido.")
        return # Encerra a função em caso de erro

    # 2. Processamento e Saída (Estrutura de Decisão)
    print("-------------------------------")
    
    if numero > 0:
        # Estrutura SE (if)
        print(f"O número ({numero}) é POSITIVO.")
    elif numero < 0:
        # Estrutura SENAO SE (elif)
        print(f"O número ({numero}) é NEGATIVO.")
    else:
        # Estrutura SENAO (else)
        # Se não é maior que zero e não é menor que zero, só pode ser zero.
        print("O número digitado é ZERO.")
        
    print("-------------------------------")

# Executa o algoritmo
classificar_numero()

10 Ler duas notas, calcular a média e informar se o aluno está
# aprovado (média >= 6.0) ou reprovado.

MEDIA_MINIMA_APROVACAO = 6.0 # Constante de regra

def verificar_situacao_aluno():
    """
    Lê as duas notas, calcula a média e aplica a regra de aprovação.
    """
    
    print("--- Verificador de Aprovação ---")
    
    # 1. Entrada de Dados com Tratamento de Erro
    try:
        # Nota da primeira prova (usa float para aceitar decimais)
        nota1 = float(input("Digite a nota da primeira prova: "))
        
        # Nota da segunda prova
        nota2 = float(input("Digite a nota da segunda prova: "))
        
        # Validação simples de notas (opcional, mas recomendado)
        if nota1 < 0 or nota2 < 0:
            print("\nERRO: As notas não podem ser negativas.")
            return

    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite apenas números para as notas.")
        return 

    # 2. Processamento
    # Cálculo da Média Aritmética
    media = (nota1 + nota2) / 2
    
    # 3. Saída de Dados e Estrutura de Decisão
    print("\n----------------------------------------")
    print(f"Média Calculada: {media:.2f}")
    
    # Regra: Aprovado se Média >= 6.0, Reprovado caso contrário.
    if media >= MEDIA_MINIMA_APROVACAO:
        print("SITUAÇÃO: ALUNO APROVADO!")
    else:
        print("SITUAÇÃO: ALUNO REPROVADO.")
        
    print("----------------------------------------")

# Executa o algoritmo
verificar_situacao_aluno() 

11 Ler três números e exibir qual deles é o maior.

def encontrar_maior():
    """Lê três números e usa a lógica de comparação para encontrar o maior."""

    print("--- Encontra o Maior de Três Números ---")
    
    # 1. Entrada de Dados
    try:
        # Lê os três números. Usamos float() para aceitar inteiros e decimais.
        n1 = float(input("Digite o primeiro número: "))
        n2 = float(input("Digite o segundo número: "))
        n3 = float(input("Digite o terceiro número: "))
        
    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite apenas números válidos.")
        return # Encerra a função em caso de erro

    # 2. Processamento e Saída (Lógica de Comparação)
    maior = n1 # Assume que o primeiro número é o maior inicialmente
    
    # Compara o segundo número com o maior atual
    if n2 > maior:
        maior = n2
        
    # Compara o terceiro número com o maior atual
    if n3 > maior:
        maior = n3
        
    # OU usando a função max() do Python (forma mais simples e direta):
    # maior = max(n1, n2, n3)

    print("----------------------------------------")
    print(f"Os números digitados foram: {n1}, {n2}, {n3}")
    print(f"O MAIOR número é: {maior}")
    print("----------------------------------------")

# Executa o algoritmo
encontrar_maior()

12  Ler o salário de um funcionário e calcular o novo salário com aumento
# de 15% (até R$ 1.500) ou 10% (acima de R$ 1.500).

LIMITE_SALARIAL = 1500.0  # Limite de corte para as regras de aumento
AUMENTO_ALTO = 0.10       # 10% de aumento para salários acima do limite
AUMENTO_BAIXO = 0.15      # 15% de aumento para salários até o limite

def calcular_novo_salario():
    """
    Lê o salário do usuário, aplica a regra de aumento e exibe o novo valor.
    """
    
    print("--- Calculadora de Reajuste Salarial ---")
    
    # 1. Entrada de Dados e Tratamento de Erro
    try:
        # Lê o salário atual. Usa float() para aceitar valores monetários.
        salario_atual = float(input("Digite o salário atual do funcionário (R$): "))
        
        if salario_atual < 0:
            print("\nERRO: O salário deve ser um valor positivo.")
            return

    except ValueError:
        print("\nERRO: Entrada inválida. Por favor, digite um valor numérico para o salário.")
        return

    # Variáveis para armazenar o valor do aumento e o novo salário
    percentual_aumento = 0.0
    valor_aumento = 0.0
    
    # 2. Processamento (Estrutura de Decisão para as Regras)
    # [Image of Fluxograma de Estrutura de Decisão]

    if salario_atual <= LIMITE_SALARIAL:
        # Regra 1: Salário até R$ 1.500 (inclusive) -> 15% de aumento
        percentual_aumento = AUMENTO_BAIXO
    else:
        # Regra 2: Salário acima de R$ 1.500 -> 10% de aumento
        percentual_aumento = AUMENTO_ALTO
        
    # Calcula o valor do aumento e o novo salário
    valor_aumento = salario_atual * percentual_aumento
    novo_salario = salario_atual + valor_aumento
    
    # 3. Saída de Dados
    print("\n----------------------------------------")
    print(f"Salário Atual: R$ {salario_atual:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print(f"Percentual de Aumento Aplicado: {percentual_aumento * 100:.0f}%")
    print(f"Valor do Aumento: R$ {valor_aumento:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print(f"NOVO SALÁRIO: R$ {novo_salario:,.2f}".replace(",", "X").replace(".", ",").replace("X", "."))
    print("----------------------------------------")

# Executa o algoritmo
calcular_novo_salario()

13 Exibir na tela todos os números inteiros de 1 a 10.

def contar_ate_dez():
    """
    Usa um loop for para iterar e imprimir os números de 1 a 10.
    A função range(1, 11) gera números começando em 1 (inclusivo) e 
    terminando antes de 11 (exclusivo).
    """
    
    print("--- Contagem de 1 a 10 ---")
    
    # Início do loop (Estrutura de Repetição)
    # 
    for numero in range(1, 11):
        # Exibe o número atual da iteração
        print(numero) 
        
    print("--------------------------")

# Executa o algoritmo
contar_ate_dez()

14 Ler 10 números fornecidos pelo usuário, calcular a soma e a média aritmética.

TOTAL_NUMEROS = 10  # Constante para o total de números a ler

def calcular_media_dez_numeros():
    """Lê 10 números do usuário, calcula a soma e exibe a média."""

    soma = 0.0  # Acumulador para a soma, inicializado em zero

    print("--- Calculadora de Média Aritmética ---")
    print(f"O programa lerá {TOTAL_NUMEROS} números para calcular a média.")

    # 1. Laço de Repetição para Leitura e Soma
    # O loop executa 10 vezes (de 0 até 9).
    # O CONTADOR no prompt é ajustado para mostrar o número correto (i+1).
    for i in range(TOTAL_NUMEROS):
        while True:
            try:
                # Pede o número e converte para float (REAL)
                numero = float(input(f"Digite o {i + 1}º número: "))
                
                # Acumula a soma
                soma += numero
                break  # Sai do loop interno se a entrada for válida
            
            except ValueError:
                # Trata o erro se a entrada não for numérica
                print("ERRO: Entrada inválida. Por favor, digite um número.")
    
    # 2. Processamento (Cálculo da Média)
    # Fórmula: Média = Soma Total / Quantidade
    media = soma / TOTAL_NUMEROS

    # 3. Saída de Dados
    print("\n----------------------------------------")
    print(f"Soma Total dos {TOTAL_NUMEROS} números: {soma:.2f}")
    print(f"A Média Aritmética é: {media:.2f}")
    print("----------------------------------------")

# Executa o algoritmo
calcular_media_dez_numeros()

15 def gerar_tabuada_simples():
    print("--- Gerador de Tabuada Simples ---")
    
    numero_base = int(input("Digite o número para o qual deseja a tabuada: "))
            
    print("\n----------------------------------------")
    print(f"TABUADA DO {numero_base}:")
    print("----------------------------------------")
    
    for i in range(1, 11):
        print(f"{numero_base} x {i:2} = {numero_base * i}")
        
    print("----------------------------------------")

gerar_tabuada_simples()

lista lpa exercicios 3 
________________________________________________
1 LIMITE_MIN = -10.0
LIMITE_MAX = 60.0
VALOR_NULO_TRATADO = -999.0

def processar_dado_iot(dado_bruto):
    print(f"\n--- Processando dado do sensor {dado_bruto.get('id')} ---")

    valor_leitura = dado_bruto.get('valor')
    dado_validado = True 
    
    dado_limpo = dado_bruto.copy()

    if valor_leitura is None:
        dado_limpo['valor'] = VALOR_NULO_TRATADO
        dado_validado = False
        print(f"AVISO: Leitura nula/ausente detectada. Valor substituído por {VALOR_NULO_TRATADO}.")
        
    elif not (LIMITE_MIN <= valor_leitura <= LIMITE_MAX):
        print(f"ALERTA: Dado fora de faixa ({valor_leitura}). Limites: [{LIMITE_MIN}, {LIMITE_MAX}].")
        print("Ação: PACOTE DESCARTADO.")
        return None
    
    status = "OK" if dado_validado else "NULO_TRATADO"
    dado_limpo['status_validacao'] = status
    
    print(f"Resultado: {status}. Dado limpo e pronto para armazenamento.")
    return dado_limpo

pacote_ok = {'timestamp': '2025-01-01T10:00:00', 'id': 'SENSOR-001', 'valor': 25.5}
pacote_nulo = {'timestamp': '2025-01-01T10:01:00', 'id': 'SENSOR-002', 'valor': None}
pacote_fora_faixa = {'timestamp': '2025-01-01T10:02:00', 'id': 'SENSOR-003', 'valor': 65.2}
pacote_negativo = {'timestamp': '2025-01-01T10:03:00', 'id': 'SENSOR-004', 'valor': -15.0}

dados = [pacote_ok, pacote_nulo, pacote_fora_faixa, pacote_negativo]
resultados_finais = []

print("--- INÍCIO DA EXECUÇÃO DO PIPELINE ---")

for dado in dados:
    resultado = processar_dado_iot(dado)
    if resultado is not None:
        resultados_finais.append(resultado)

print("\n\n--- DADOS FINAIS PRONTOS PARA O BANCO DE DADOS (BD) ---")
for dado in resultados_finais:
    print(dado)
print("--- FIM DA EXECUÇÃO ---")

2 ALGORITMO Normalizacao_Nomes

VAR
NOME_BRUTO: TEXTO      // Nome inserido pelo usuário
NOME_LIMPO_ESPACOS: TEXTO
NOME_SEM_ACENTOS: TEXTO
NOME_FINAL: TEXTO      // Nome normalizado e padronizado

INICIO
ESCREVA "--- Normalizador de Nomes Próprios ---"
ESCREVA "Insira o nome a ser normalizado:"
LEIA NOME_BRUTO

// 1. Limpeza de Espaços Extras
// Remove espaços no início e fim (TRIM) e substitui sequências de múltiplos espaços por um único.
NOME_LIMPO_ESPACOS <- TRIM(NOME_BRUTO)
NOME_LIMPO_ESPACOS <- SUBSTITUIR_MULTIPLOS_ESPACOS(NOME_LIMPO_ESPACOS)

// 2. Remoção de Acentos (Eliminação de Diacríticos)
// Substitui caracteres acentuados por seus equivalentes sem acento.
NOME_SEM_ACENTOS <- REMOVER_ACENTOS(NOME_LIMPO_ESPACOS)

// 3. Padronização para Título (Title Case)
// Converte a string para minúsculas e então capitaliza a primeira letra de cada palavra.
NOME_FINAL <- FORMATAR_TITULO(NOME_SEM_ACENTOS)

// 4. Saída
ESCREVA "----------------------------------------"
ESCREVA "Nome Bruto: ", NOME_BRUTO
ESCREVA "Nome Normalizado: ", NOME_FINAL
ESCREVA "----------------------------------------"

FIM_ALGORITMO

3 import re
import unicodedata

LIMITE_SIMILARIDADE = 0.80

def limpar_nome(nome):
    nome_sem_acentos = unicodedata.normalize('NFKD', nome).encode('ASCII', 'ignore').decode('utf-8')
    nome_limpo = re.sub(r'\s+', '', nome_sem_acentos.lower())
    
    return nome_limpo

def calcular_similaridade_nome(nome1, nome2):
    limpo1 = limpar_nome(nome1)
    limpo2 = limpar_nome(nome2)
    
    if not limpo1 or not limpo2:
        return 0.0

    set1 = set(limpo1)
    set2 = set(limpo2)
    
    intersecao = set1.intersection(set2)
    uniao = set1.union(set2)
    
    similaridade = len(intersecao) / len(uniao)
    
    return similaridade

def encontrar_duplicados(lista_clientes):
    pares_duplicados = []
    num_clientes = len(lista_clientes)
    
    print(f"\n--- Iniciando análise de {num_clientes} registros para duplicidade ---")

    for i in range(num_clientes):
        c1 = lista_clientes[i]
        
        for j in range(i + 1, num_clientes):
            c2 = lista_clientes[j]
            
            if c1['dt_nasc'] == c2['dt_nasc']:
                
                similaridade = calcular_similaridade_nome(c1['nome'], c2['nome'])
                
                if similaridade >= LIMITE_SIMILARIDADE:
                    
                    print("\n[DUPLICIDADE ENCONTRADA]")
                    print(f"ID 1: {c1['id']} | Nome: {c1['nome']}")
                    print(f"ID 2: {c2['id']} | Nome: {c2['nome']}")
                    print(f"Data de Nasc: {c1['dt_nasc']}")
                    print(f"Similaridade de Nome: {similaridade*100:.2f}% (LIMITE: {LIMITE_SIMILARIDADE*100:.0f}%)")
                    
                    pares_duplicados.append((c1['id'], c2['id']))
    
    return pares_duplicados

clientes_db = [
    {'id': 'CLI001', 'nome': 'JOÃO DÁ SÍLVA', 'dt_nasc': '1990-05-15'},
    {'id': 'CLI002', 'nome': 'Maria Aparecida', 'dt_nasc': '1985-11-20'},
    {'id': 'CLI003', 'nome': 'Joao Da Silva', 'dt_nasc': '1990-05-15'}, 
    {'id': 'CLI004', 'nome': 'Mária Aparedida', 'dt_nasc': '1985-11-21'}, 
    {'id': 'CLI005', 'nome': 'Pedro Henrique', 'dt_nasc': '1990-05-15'}, 
]

duplicados = encontrar_duplicados(clientes_db)

print("\n--------------------------------------------")
print("RELATÓRIO FINAL:")
print(f"Total de pares duplicados para consolidação: {len(duplicados)}")
for id1, id2 in duplicados:
    print(f" -> Consolidar {id1} e {id2}")
print("--------------------------------------------")

4 import math

def calcular_digito_verificador(id_base_numerico):
    id_base_str = str(id_base_numerico)
    id_base_reverso = id_base_str[::-1]
    
    pesos_base = [2, 3, 4, 5, 6, 7, 8, 9]
    tamanho = len(id_base_reverso)
    
    total_soma = 0
    
    for i in range(tamanho):
        digito = int(id_base_reverso[i])
        peso = pesos_base[i % len(pesos_base)]
        total_soma += digito * peso
        
    resto = total_soma % 11
    
    if resto == 0 or resto == 1:
        digito_verificador = 0
    else:
        digito_verificador = 11 - resto
        
    return digito_verificador

def gerar_id_completo(id_base_numerico):
    digito = calcular_digito_verificador(id_base_numerico)
    id_completo = f"{id_base_numerico}-{digito}"
    return id_completo

def verificar_id(id_completo):
    partes = id_completo.split('-')
    if len(partes) != 2:
        return False
        
    try:
        id_base_str = partes[0]
        digito_verificador_recebido = int(partes[1])
        id_base_numerico = int(id_base_str)
    except ValueError:
        return False

    digito_verificador_calculado = calcular_digito_verificador(id_base_numerico)
    
    return digito_verificador_recebido == digito_verificador_calculado

id_teste1 = 123456789
id_teste2 = 98765

id_completo1 = gerar_id_completo(id_teste1)
id_completo2 = gerar_id_completo(id_teste2)

print("--- Gerador de Identificador Único com Verificador (Mod 11) ---")
print(f"ID Base 1: {id_teste1} -> ID Completo: {id_completo1}")
print(f"ID Base 2: {id_teste2} -> ID Completo: {id_completo2}")

print("\n--- Teste de Validação ---")
print(f"Verificando {id_completo1}: {verificar_id(id_completo1)}")
print(f"Verificando {id_completo2}: {verificar_id(id_completo2)}")
print(f"Verificando ID Inválido (123456789-9): {verificar_id('123456789-9')}")
print("-------------------------------------------------------------")

5 import re

TAMANHO_MINIMO_EMAIL = 5
TAMANHO_TELEFONE_DDD = 10
TAMANHO_CEP_LIMPO = 8

def remover_nao_numeros(texto):
    return re.sub(r'\D', '', texto)

def validar_formulario():
    erros = []

    print("--- Simulação de Validação de Formulário ---")
    print("Insira os dados a serem validados (Simulação):")

    try:
        EMAIL = input("E-mail: ")
        TELEFONE = input("Telefone: ")
        CEP = input("CEP: ")
    except EOFError:
        return

    if EMAIL.find("@") == -1 or len(EMAIL) < TAMANHO_MINIMO_EMAIL:
        erros.append("O campo E-mail está inválido. Formato esperado: user@domain.")

    telefone_limpo = remover_nao_numeros(TELEFONE)
    if len(telefone_limpo) < TAMANHO_TELEFONE_DDD:
        erros.append("O campo Telefone deve conter pelo menos 10 dígitos (incluindo DDD).")

    cep_limpo = remover_nao_numeros(CEP)
    if len(cep_limpo) != TAMANHO_CEP_LIMPO:
        erros.append("O campo CEP deve conter exatamente 8 dígitos numéricos.")

    print("\n--- Relatório de Validação ---")

    if len(erros) == 0:
        print("SUCESSO: Todos os campos são válidos. Formulário pode ser processado.")
    else:
        print(f"ERRO: O formulário contém {len(erros)} campos inválidos. Verifique os erros abaixo.")
        print("Detalhes dos Erros:")
        for mensagem in erros:
            print(f"- {mensagem}")

    print("--------------------------------------------")

validar_formulario()import re

TAMANHO_MINIMO_EMAIL = 5
TAMANHO_TELEFONE_DDD = 10
TAMANHO_CEP_LIMPO = 8

def remover_nao_numeros(texto):
    return re.sub(r'\D', '', texto)

def validar_formulario():
    erros = []

    print("--- Simulação de Validação de Formulário ---")
    print("Insira os dados a serem validados (Simulação):")

    try:
        EMAIL = input("E-mail: ")
        TELEFONE = input("Telefone: ")
        CEP = input("CEP: ")
    except EOFError:
        return

    if EMAIL.find("@") == -1 or len(EMAIL) < TAMANHO_MINIMO_EMAIL:
        erros.append("O campo E-mail está inválido. Formato esperado: user@domain.")

    telefone_limpo = remover_nao_numeros(TELEFONE)
    if len(telefone_limpo) < TAMANHO_TELEFONE_DDD:
        erros.append("O campo Telefone deve conter pelo menos 10 dígitos (incluindo DDD).")

    cep_limpo = remover_nao_numeros(CEP)
    if len(cep_limpo) != TAMANHO_CEP_LIMPO:
        erros.append("O campo CEP deve conter exatamente 8 dígitos numéricos.")

    print("\n--- Relatório de Validação ---")

    if len(erros) == 0:
        print("SUCESSO: Todos os campos são válidos. Formulário pode ser processado.")
    else:
        print(f"ERRO: O formulário contém {len(erros)} campos inválidos. Verifique os erros abaixo.")
        print("Detalhes dos Erros:")
        for mensagem in erros:
            print(f"- {mensagem}")

    print("--------------------------------------------")

validar_formulario()

#codigo ficando muito grande , o restante esta no "cont_list3.py"