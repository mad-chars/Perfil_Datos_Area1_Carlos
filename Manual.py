# =============================================
# Prepa Área I - Perfil y Procesamiento de Datos
# Autor: Carlos Daniel Morales Aguilar (demo)
# Requisitos de color en Windows: pip install colorama
# =============================================

import sys
import time
from datetime import date

# --- Colores (ANSI), con fallback para Windows usando colorama ---
try: 
    from colorama import init, Fore,Style
    init(autoreset=True)
    RED, YEL, GRN, CYN, MAG, RST = Fore.RED, Fore.YELLOW, Fore.GREEN, Fore.CYAN, Fore.MAGENTA, Style.RESET_ALL
except Exception:
    # Sin colorama: cadenas vacías (no habrá color, pero todo sigue funcionando)
    RED = YEL = GRN = CYN = MAG = RST = ""

def barra_progreso(pasos=40, delay=0.05, titulo="Procesando datos..."):
    """Imprime una barra de progreso con cambio de color segun el avance."""
    print(f"\n{titulo}\n")
    for i in range(pasos + 1):
        pct = int ((i / pasos) * 100)
        
        # Selección de color por tramo
        if pct < 45:
            color = RED
        elif pct < 75:
            color = YEL
        else:
            color = GRN
            
        # Construcción de la barra
        llenos ="█" * i
        vacios = " " * (pasos - i)
        sys.stdout.write(f"\r{color}[{llenos}{vacios}] {pct:3d}%{RST}")
        sys.stdout.flush( )
        time.sleep(delay)
    print ( ) # salto de línea final
    
print(f"{MAG}Bienvenidos a Python - Nivel Prepa (Área I) 🫡{RST}")
print("=" * 60)
print("Captura de datos para análisis personalizado.\n")

# ---Entrada de datos ---
nombre = input("Nombre completo: ")
pasatiempo = input("Pasatiempo o hobby científico/teconológico: ")
materia = input("Materia favorita de Área I (Mate/Física/Química/Biol./Comp.): ")

# Cumpleaños
print("\nVamos a calcular cuántos días faltan para tu cumpleaños🎂")
while True:
    try:
        dia = int(input("Día de tu cumpleaños (1-31): "))
        mes = int(input("Mes de tu cumpleaños (1-12): "))
        # Validación mínima rápida (no captura casos como 31/02, está bien para clase)
        if not(1 <= dia <= 31 and 1 <= mes <= 12):
            raise ValueError
        break
    except ValueError:
        print(f"{RED}⚠️ Por favor ingresa números válidos para día y mes. {RST}")
        
# Calificaciones
print("\nIngresa tres calificaciones (0 a 10) para calcular tu promedio:")
def leer_calif(n):
    while True:
        try:
            c = float(input(f" Calificación {n}: "))
            if not(0 <= c <= 10):
                raise ValueError
            return c
        except ValueError:
            print("{RED} ⚠️ Ingresa un número válido (0 o más).{RST}")

c1 = leer_calif(1)
c2 = leer_calif(2)
c3 = leer_calif(3)

# Hábitos de estudio
while True:
    try:
        horas_semana = float(input("\nHoras de estudio por semana (ej. 6.5):"))
        if horas_semana < 0:
            raise ValueError
        break
    except ValueError:
        print(f"{RED}⚠️  Ingresa un número  válido (0 o más).{RST}")
                    
# --- Cálculos ---
# Días para el cumpleaños
hoy = date.today( )
try:
    cumple = date(hoy.year, mes, dia)
except ValueError:
    # Si el usuario tecleó un día inválido para el mes (p. ej., 31/02), envía al último día posible.
    # *Nota didáctica:* Este ajuste sencillo evita errores y sirve para discutir validación de fechas.
    # Para un control estricto, habría que pedir la fecha completa o usar calendar.monthrange.
    ultimo_dia_mes = [31, 29 if (hoy.year % 4 == 0 and (hoy.year % 100 != 0 or hoy.year % 400 == 0))
else 28,
                      31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mes-1]
    cumple = date(hoy.year, mes, min(dia, ultimo_dia_mes))
    
if cumple < hoy:
    # Próximo año si ya pasó
    try:
        cumple = date(hoy.year + 1, mes, dia)
    except ValueError:
        ultimo_dia_mes = [31, 29 if ((hoy.year+1) % 4 == 0 and ((hoy.year+1) % 100 != 0 or (hoy.year+1)
% 400 == 0)) else 28,
                          31, 30, 31, 30, 31, 31, 30, 31, 30, 31][mes-1]
        cumple = date(hoy.year + 1, mes, min(dia, ultimo_dia_mes))
        
dias_faltan = (cumple - hoy).days

promedio = round((c1 + c2 + c3) / 3, 2)
horas_mes_aprox = round(horas_semana * 4.3, 1)  # 4.3 semanas = promedio mensual 

# --- Progress bar con color variable ---
barra_progreso(pasos=40, delay=0.04, titulo="Analizando información y generando reporte...")

# --- Reporte final ---
print("\n" "=" * 60)
print(f"{CYN}REPORTE PERSONALIZADO{RST}")
print("-" * 60)
print(f"👤 Alumno: {nombre}")
print(f"💡 Hobby/Interés: {pasatiempo}")
print(f"📚 Materia Área I favorita: {materia}")
print(f"🎂 Días para tu cumpleaños: {dias_faltan} día(s)")
print(f"📊 Promedio (3 materias): {promedio}")
print(f"⏱️ Estudio semanal: {horas_semana} h → Estimado mensual: {horas_mes_aprox} h")

# Recomendación breve según promedio
if promedio >= 9:
    msg = "Excelente desempeño: mantén tu ritmo y busca retos (olimpiadas, proyectos, investigación)."
elif promedio >= 9:
    msg = "Buen nivel: refuerza puntos débiles con ejercicios avanzados y simuladores."
elif promedio >= 7:
    msg = "Vas bien, pero puedes subir: organiza sesiones cortas y constantes; repasa fundamentos."
else: 
    msg = "Atención: crea un plan de estudio semanal, resuelve gías base y solicita asesorías."
    
print(f"\n⏱️ Recomendación: {msg}")
print("=" * 60)
print(f"{GRN}¡Datos procesados con éxito🚀{RST}")