import machine
import utime
# --- CONFIGURACIÓN DE PINES ---
# Orden: 4 Pantallas, 2 Focos, 1 Ventilador
pines_out = [16, 17, 18, 19, 20, 21, 22]
reles = [machine.Pin(p, machine.Pin.OUT) for p in pines_out]
# Botón conectado a GP15 (con resistencia interna Pull-Up)
boton_off = machine.Pin(15, machine.Pin.IN, machine.Pin.PULL_UP)
# --- LÓGICA DE SECUENCIAS ---
def encendido_secuencial():
 print(">>> INICIANDO SISTEMA...")
 # 1. Ventilador primero (Seguridad térmica)
 print("Ventilador: ON")
 reles[6].value(1)
 utime.sleep(2)

 # 2. Pantallas cada 10 segundos
 for i in range(4):
 print(f"Pantalla {i+1}: ON")
 reles[i].value(1)
 utime.sleep(10)

 # 3. Focos LED al final
 print("Iluminación Ambiente: ON")
 reles[4].value(1)
 reles[5].value(1)
 print(">>> SISTEMA TOTALMENTE OPERATIVO\n")
def apagado_secuencial():
 print("\n>>> BOTÓN PRESIONADO: CERRANDO SISTEMA...")

 # 1. Apagar Focos primero
 print("Iluminación: OFF")
 reles[4].value(0)
 reles[5].value(0)
 utime.sleep(2)

 # 2. Apagar Pantallas a destiempo (de la 4 a la 1)
 for i in range(3, -1, -1):
 print(f"Pantalla {i+1}: OFF")
 reles[i].value(0)
 utime.sleep(5) # Apagado más rápido que el encendido (5s)

 # 3. Apagar Ventilador al último
 print("Ventilador: OFF. Adiós.")
 reles[6].value(0)
# --- BUCLE PRINCIPAL ---
encendido_secuencial()
while True:
 # Si el botón se presiona, el valor baja a 0
 if boton_off.value() == 0:
 apagado_secuencial()
 print("SISTEMA APAGADO. Reinicie para volver a encender.")
 break
 utime.sleep(0.1)
