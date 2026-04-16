# 1. Leer secuencia
secuencia = input("Ingrese la secuencia de ADN: ")

# 2. Convertir a mayúsculas
secuencia = secuencia.upper()

# 3. Validar si está vacía
if len(secuencia) == 0:
    print("Error: secuencia vacía")
    exit()

# 4. Validar caracteres
es_valida = True
for caracter in secuencia:
    if caracter not in ["A", "T", "C", "G"]:
        es_valida = False
        break

if not es_valida:
    print("Error: caracteres inválidos")
    exit()

# 5. Contar nucleótidos
count_a = 0
count_t = 0
count_c = 0
count_g = 0

for caracter in secuencia:
    if caracter == "A":
        count_a = count_a + 1
    elif caracter == "T":
        count_t = count_t + 1
    elif caracter == "C":
        count_c = count_c + 1
    elif caracter == "G":
        count_g = count_g + 1

# 6. Mostrar resultados
total = count_a + count_t + count_c + count_g

print("Nucleotide count:")
print("A:", count_a)
print("T:", count_t)
print("C:", count_c)
print("G:", count_g)
print("Total:", total)
