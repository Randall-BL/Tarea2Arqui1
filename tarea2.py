# ============================
# Arquitecturas CISC y RISC
# ============================

# Memoria intercalada: [A0, B0, A1, B1, ..., A9, B9, resultados vacíos]
memoria = []
for i in range(10):
    memoria.append({2*i: i+1})       # Vector A = [1..10]
    memoria.append({2*i+1: i+11})    # Vector B = [11..20]
for i in range(10):
    memoria.append({20+i: 0})        # Resultados en 20..29


# --- Utilidades de memoria ---
def leer(direccion):
    for celda in memoria:
        if direccion in celda:
            return celda[direccion]

def escribir(direccion, valor):
    for celda in memoria:
        if direccion in celda:
            celda[direccion] = valor


# ======================
# Modelo CISC con SUMMEM
# ======================
def SUMMEM(direccion, destino):
    """ Suma memoria[direccion] + memoria[direccion+1] y guarda en destino """
    a = leer(direccion)
    b = leer(direccion+1)
    escribir(destino, a+b)

def ejecutar_CISC():
    instrucciones = 0
    ciclos = 0
    for i in range(0, 20, 2):  # pares intercalados A,B
        SUMMEM(i, 20 + i//2)  # resultado en 20..29
        instrucciones += 1
        ciclos += 3  # cada SUMMEM = 3 ciclos
    return instrucciones, ciclos


# ======================
# Modelo RISC (simulador ASM)
# ======================
registros = {"R1": 0, "R2": 0, "R3": 0}

def LOAD(reg, direccion):
    registros[reg] = leer(direccion)
    return 1  # 1 ciclo

def ADD(reg_dest, reg1, reg2):
    registros[reg_dest] = registros[reg1] + registros[reg2]
    return 1  # 1 ciclo

def STORE(direccion, reg):
    escribir(direccion, registros[reg])
    return 1  # 1 ciclo

def ejecutar_RISC():
    instrucciones = 0
    ciclos = 0
    for i in range(0, 20, 2):  # pares A,B
        instrucciones += 1; ciclos += LOAD("R1", i)
        instrucciones += 1; ciclos += LOAD("R2", i+1)
        instrucciones += 1; ciclos += ADD("R3", "R1", "R2")
        instrucciones += 1; ciclos += STORE(20 + i//2, "R3")
    return instrucciones, ciclos


# ======================
# Ejecución
# ======================
instr_CISC, ciclos_CISC = ejecutar_CISC()
instr_RISC, ciclos_RISC = ejecutar_RISC()

print("Resultados CISC:")
print("Instrucciones:", instr_CISC)
print("Ciclos:", ciclos_CISC)

print("\nResultados RISC:")
print("Instrucciones:", instr_RISC)
print("Ciclos:", ciclos_RISC)

resultado = [leer(20+i) for i in range(10)]
print("\nVector resultado:", resultado)
