# # continuaçao exercicios parte 5

# # 24. Rotacione uma matriz quadrada N×N 90 graus no sentido horário,
# # in-place (transposição + reversão de linhas).

# 24 def rotacionar_matriz(matriz):
#     n = len(matriz)
    
#     for i in range(n):
#         for j in range(i + 1, n):
#             matriz[i][j], matriz[j][i] = matriz[j][i], matriz[i][j]
            
#     for i in range(n):
#         matriz[i].reverse()
        
#     return matriz

# matriz_original = [
#     [1, 2, 3, 4],
#     [5, 6, 7, 8],
#     [9, 10, 11, 12],
#     [13, 14, 15, 16]
# ]

# def imprimir_matriz(matriz):
#     for linha in matriz:
#         print(linha)

# print("Matriz Original:")
# imprimir_matriz(matriz_original)

# matriz_rotacionada = rotacionar_matriz(matriz_original)

# print("\nMatriz Rotacionada 90 Graus (Horário):")
# imprimir_matriz(matriz_rotacionada)

# 25 (transposição + reversão de linhas).

# 25. 25. Calcule o caminho de menor custo em uma grade N×M com movimentos apenas
# para direita ou baixo, usando programação dinâmica (tabela de custos cumulativos).

# 25 def menor_custo_caminho(grade):
#     linhas = len(grade)
#     colunas = len(grade[0])
    
#     # Inicializa a tabela DP com o mesmo tamanho da grade de custos
#     dp = [[0] * colunas for _ in range(linhas)]
    
#     # Define o custo do ponto de partida (canto superior esquerdo)
#     dp[0][0] = grade[0][0]
    
#     # Preenche a primeira linha (só pode vir da esquerda)
#     for c in range(1, colunas):
#         dp[0][c] = dp[0][c - 1] + grade[0][c]
        
#     # Preenche a primeira coluna (só pode vir de cima)
#     for l in range(1, linhas):
#         dp[l][0] = dp[l - 1][0] + grade[l][0]
        
#     # Preenche o restante da tabela
#     for l in range(1, linhas):
#         for c in range(1, colunas):
#             # O menor custo para (l, c) é o menor entre (l-1, c) [cima] e (l, c-1) [esquerda]
#             dp[l][c] = grade[l][c] + min(dp[l - 1][c], dp[l][c - 1])
            
#     # O menor custo total está no canto inferior direito
#     return dp[linhas - 1][colunas - 1], dp

# # --- Exemplo de Uso ---
# grade_custos = [
#     [1, 3, 1],
#     [1, 5, 1],
#     [4, 2, 1]
# ]

# custo_minimo, tabela_dp = menor_custo_caminho(grade_custos)

# print("Grade de Custos:")
# for linha in grade_custos:
#     print(linha)

# print("\nTabela de Custos Cumulativos (DP):")
# for linha in tabela_dp:
#     print(linha)

# print(f"\nCaminho de Menor Custo: {custo_minimo}")

# 26 26. Implemente um gerador de números pseudoaleatórios por congruência linear:
# X_{n+1} = (a*X_n + c) mod m; escreva funções para inicializar semente e gerar próximo valor.

# 26 class LCG:
#     def __init__(self, seed, a, c, m):
#         self.state = seed
#         self.a = a
#         self.c = c
#         self.m = m

#     def next_int(self):
#         self.state = (self.a * self.state + self.c) % self.m
#         return self.state

#     def next_float(self):
#         self.state = (self.a * self.state + self.c) % self.m
#         return self.state / self.m

# semente_inicial = 12345
# multiplicador = 1664525
# incremento = 1013904223
# modulo = 2**32

# gerador = LCG(semente_inicial, multiplicador, incremento, modulo)

# print(f"Semente Inicial: {semente_inicial}")
# print(f"Parâmetros (a={multiplicador}, c={incremento}, m={modulo})")
# print("\nPrimeiros 10 Números Aleatórios Inteiros Gerados (0 a m-1):")

# for _ in range(10):
#     numero_inteiro = gerador.next_int()
#     print(numero_inteiro)
    
# gerador_float = LCG(semente_inicial + 1, multiplicador, incremento, modulo)
# print("\nPrimeiros 5 Números Aleatórios Flutuantes Gerados (0 a 1):")
# for _ in range(5):
#     numero_float = gerador_float.next_float()
#     print(numero_float)

# 27 HEX_DIGITS = {'0': 0, '1': 1, '2': 2, '3': 3, '4': 4, '5': 5, '6': 6, '7': 7, '8': 8, '9': 9, 'A': 10, 'B': 11, 'C': 12, 'D': 13, 'E': 14, 'F': 15}
# DEC_TO_HEX = {v: k for k, v in HEX_DIGITS.items()}

# def para_decimal(numero, base_origem):
#     numero = str(numero).upper()
#     decimal = 0
#     potencia = 0
    
#     for digito in reversed(numero):
#         if base_origem == 16:
#             if digito not in HEX_DIGITS:
#                 raise ValueError("Dígito inválido para base 16.")
#             valor_digito = HEX_DIGITS[digito]
#         else:
#             if not ('0' <= digito <= '9') or int(digito) >= base_origem:
#                 raise ValueError(f"Dígito inválido para base {base_origem}.")
#             valor_digito = int(digito)

#         decimal += valor_digito * (base_origem ** potencia)
#         potencia += 1
        
#     return decimal

# def de_decimal(decimal, base_destino):
#     if decimal == 0:
#         return "0"
        
#     resultado = ""
    
#     while decimal > 0:
#         resto = decimal % base_destino
        
#         if base_destino == 16:
#             digito = DEC_TO_HEX[resto]
#         else:
#             digito = str(resto)
            
#         resultado = digito + resultado
#         decimal //= base_destino
        
#     return resultado

# def converter_bases(numero, base_origem, base_destino):
#     if base_origem == base_destino:
#         return str(numero)

#     if base_origem == 10:
#         if not isinstance(numero, int) or numero < 0:
#             raise ValueError("O número decimal deve ser um inteiro não-negativo.")
#         decimal = numero
#     else:
#         decimal = para_decimal(numero, base_origem)

#     if base_destino == 10:
#         return str(decimal)
#     else:
#         return de_decimal(decimal, base_destino)

# # --- Exemplo de Uso ---
# print("--- Conversões Válidas ---")
# try:
#     # Binário (2) para Hexadecimal (16)
#     binario_str = "11010110"
#     hexa_str = converter_bases(binario_str, 2, 16)
#     print(f"B2: {binario_str} -> B16: {hexa_str}") # D6

#     # Octal (8) para Decimal (10)
#     octal_str = "75"
#     decimal_int = converter_bases(octal_str, 8, 10)
#     print(f"B8: {octal_str} -> B10: {decimal_int}") # 61

#     # Hexadecimal (16) para Binário (2)
#     hexa_input = "2F"
#     binario_output = converter_bases(hexa_input, 16, 2)
#     print(f"B16: {hexa_input} -> B2: {binario_output}") # 101111

#     # Decimal (10) para Octal (8)
#     decimal_input = 2024
#     octal_output = converter_bases(decimal_input, 10, 8)
#     print(f"B10: {decimal_input} -> B8: {octal_output}") # 3740

# except ValueError as e:
#     print(f"Erro de Conversão: {e}")

# print("\n--- Teste de Validação ---")
# try:
#     # Dígito '2' é inválido na Base 2
#     converter_bases("101210", 2, 10)
# except ValueError as e:
#     print(f"Erro Esperado: {e}")
    
# try:
#     # Dígito 'G' é inválido na Base 16
#     converter_bases("AFG", 16, 10)
# except ValueError as e:
#     print(f"Erro Esperado: {e}")

# # 28 calculo do digito:
# def calcular_dv_mod11(numero):
#     soma = 0
#     peso = 2
#     for digito in reversed(numero):
#         soma += int(digito) * peso
#         peso += 1
#         if peso > 9:
#             peso = 2
#     resto = soma % 11
#     if resto == 0 or resto == 1:
#         return '0'
#     dv = 11 - resto
#     if dv == 10:
#         return '1'
#     return str(dv)

#  validaçao da linha digital :

# def calcular_dv_mod10(numero):
#     soma = 0
#     multiplicador = 1
#     for digito in reversed(numero):
#         multiplicador = 3 - multiplicador
#         resultado = int(digito) * multiplicador
#         if resultado > 9:
#             resultado = resultado // 10 + resultado % 10
#         soma += resultado
#     resto = soma % 10
#     if resto == 0:
#         return '0'
#     return str(10 - resto)

# def validar_linha_digitavel(linha_digitavel):
#     linha_digitavel = ''.join(filter(str.isdigit, linha_digitavel))
#     if len(linha_digitavel) != 47:
#         return False
    
#     dv_geral = linha_digitavel[4]
#     campo_livre = linha_digitavel[5:47]
    
#     bloco_mod11 = linha_digitavel[0:4] + campo_livre
#     if calcular_dv_mod11(bloco_mod11) != dv_geral:
#         return False
    
#     campo1 = linha_digitavel[0:9]
#     dv1 = campo1[9-1]
#     if calcular_dv_mod10(campo1[0:8]) != dv1:
#         return False
    
#     campo2 = linha_digitavel[10:21]
#     dv2 = campo2[11-1]
#     if calcular_dv_mod10(campo2[0:10]) != dv2:
#         return False
    
#     campo3 = linha_digitavel[21:32]
#     dv3 = campo3[11-1]
#     if calcular_dv_mod10(campo3[0:10]) != dv3:
#         return False

#     return True
