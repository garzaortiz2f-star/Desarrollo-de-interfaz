import machine
import utime

# --- CONFIGURACIÓN DE PINES POR CATEGORÍA ---
# Agrupamos los componentes para que el código sea más limpio y escalable
pantallas = [machine.Pin(p, machine.Pin.OUT) for p in [16, 17, 18, 19]]
focos = [machine.Pin(p, machine.Pin.OUT) for p in [20, 21, 27]] # <-- Aquí está el 3er Foco en GP27
ventilador = machine.Pin(22, machine.Pin.OUT)
proyector = machine.Pin(26, machine.Pin.OUT)

# Botón principal
boton = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP)

sistema_encendido = False

# --- RUTINAS DE CONTROL ---
def apagar_todo_inmediato():
    for p in pantallas: p.value(0)
    for f in focos: f.value(0)
    ventilador.value(0)
    proyector.value(0)

def ejecutar_encendido():
    global sistema_encendido
    print("\n>>> INICIANDO SECUENCIA DE POTENCIA DE LA CABINA...")
    
    # 1. Refrigeración
    ventilador.value(1)
    print("Ventilador: ON")
    utime.sleep(2)
    
    # 2. Pantallas a destiempo
    for i, p in enumerate(pantallas): 
        p.value(1)
        print(f"Monitor {i+1}: ON")
        utime.sleep(10)
        
    # 3. Proyector
    proyector.value(1)
    print("Proyector: ON (Calentando...)")
    utime.sleep(5)
        
    # 4. Iluminación ambiente (Los 3 focos)
    for i, f in enumerate(focos):
        f.value(1)
        print(f"Foco LED {i+1}: ON")
        utime.sleep(1) # Un pequeño retraso de 1 seg entre cada foco para que se vea elegante
    
    sistema_encendido = True
    print(">>> SIMULADOR LISTO PARA OPERAR.")

def ejecutar_apagado():
    global sistema_encendido
    print("\n>>> INICIANDO APAGADO SEGURO...")
    
    # 1. Apagar los 3 focos primero
    for i, f in enumerate(focos):
        f.value(0)
    print("Iluminación: OFF")
    utime.sleep(2)
    
    # 2. Apagar Proyector
    proyector.value(0)
    print("Proyector: OFF")
    utime.sleep(5)
    
    # 3. Apagar Pantallas en reversa
    for i in range(3, -1, -1): 
        pantallas[i].value(0)
        print(f"Monitor {i+1}: OFF")
        utime.sleep(5)
        
    # 4. Apagar Ventilador
    print("Ventilador: OFF. Extracción de calor finalizada.")
    ventilador.value(0) 
    
    sistema_encendido = False
    print(">>> SISTEMA EN REPOSO.")

# --- INICIO DEL PROGRAMA ---
apagar_todo_inmediato() # Seguridad al conectar la luz
print("Presione el botón principal para iniciar el sistema...")

while True:
    if boton.value() == 0: 
        if not sistema_encendido:
            ejecutar_encendido()
        else:
            ejecutar_apagado()
        
        utime.sleep(0.5) # Debounce
    
    utime.sleep(0.1)
