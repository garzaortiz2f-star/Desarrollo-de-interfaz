import machine
import utime

# --- CONFIGURACIÓN DE PINES ---
# Orden: 4 Pantallas (16-19), 2 Focos (20-21), 1 Ventilador (22), 1 Proyector (26)
pines_out = [16, 17, 18, 19, 20, 21, 22, 26] 
reles = [machine.Pin(p, machine.Pin.OUT) for p in pines_out]

# Botón de encendido/apagado general en GP15
boton = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP)

sistema_encendido = False # Estado inicial

def ejecutar_encendido():
    global sistema_encendido
    print("\n>>> INICIANDO SECUENCIA DE POTENCIA DE LA CABINA...")
    
    # 1. Refrigeración primero
    reles[6].value(1) # Ventilador
    print("Ventilador extractor: ON")
    utime.sleep(2)
    
    # 2. Pantallas principales a destiempo
    for i in range(4): 
        reles[i].value(1)
        print(f"Monitor {i+1}: ON")
        utime.sleep(10)
        
    # 3. Proyector (Requiere su propio tiempo de calentamiento)
    reles[7].value(1) # Pin 26
    print("Proyector: ON (Calentando lámpara...)")
    utime.sleep(5)
        
    # 4. Iluminación ambiente al final
    reles[4].value(1); reles[5].value(1) # Focos LED
    print("Iluminación de cabina: ON")
    
    sistema_encendido = True
    print(">>> SIMULADOR LISTO PARA OPERAR.")

def ejecutar_apagado():
    global sistema_encendido
    print("\n>>> INICIANDO APAGADO SEGURO...")
    
    # 1. Apagar luces de cabina
    reles[4].value(0); reles[5].value(0) 
    print("Iluminación: OFF")
    utime.sleep(2)
    
    # 2. Apagar Proyector primero (su ventilador interno seguirá girando un rato)
    reles[7].value(0)
    print("Proyector: OFF")
    utime.sleep(5)
    
    # 3. Apagar Pantallas en reversa
    for i in range(3, -1, -1): 
        reles[i].value(0)
        print(f"Monitor {i+1}: OFF")
        utime.sleep(5)
        
    # 4. Apagar Ventilador de la estructura al final
    print("Ventilador: OFF. Extracción de calor finalizada.")
    reles[6].value(0) 
    
    sistema_encendido = False
    print(">>> SISTEMA EN REPOSO.")

# --- INICIO DEL PROGRAMA ---
# Asegurar que todo inicie apagado al conectar a la corriente
for r in reles: r.value(0)

print("Presione el botón principal para iniciar el sistema...")

while True:
    if boton.value() == 0: # Cuando se presiona el botón
        if not sistema_encendido:
            ejecutar_encendido()
        else:
            ejecutar_apagado()
        
        # Pausa para evitar que el código lea el botón dos veces por accidente (Debounce)
        utime.sleep(0.5) 
    
    utime.sleep(0.1)
