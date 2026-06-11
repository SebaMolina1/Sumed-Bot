# ============================================================
#  SUMED – Bot de Soporte Técnico Nivel 1
#  Alumno : Molina, Sebastian
#  Materia: Organización Empresarial – TPI
#  Fecha  : 19 Junio 2026
# ============================================================

import time
import random

# ── BASE DE DATOS SIMULADA ───────────────────────────────────
# Diccionario con los problemas frecuentes y sus soluciones.
# cuando no se puede resolver en Nivel 1.

BASE_DE_DATOS = {
    "1": {
        "problema": "Contraseña olvidada",
        "prioridad_critica": False,
        "solucion": [
            "Paso 1: Ingresá a portal.sumed.com.ar/reset",
            "Paso 2: Escribí tu usuario o email corporativo.",
            "Paso 3: Revisá tu casilla de correo y hacé clic en el link.",
            "Paso 4: Creá una nueva contraseña (mínimo 8 caracteres con al menos un número).",
            "Paso 5: Si el link no llega en 5 minutos, revisá la carpeta de spam."
        ]
    },
    "2": {
        "problema": "Sin conexión a internet",
        "prioridad_critica": True,
        "solucion": [
            "Paso 1: Reiniciá el router desenchufándolo 30 segundos.",
            "Paso 2: Revisá que el cable de red esté bien conectado.",
            "Paso 3: En Windows: Panel de control → Centro de redes → Diagnosticar.",
            "Paso 4: Si usás WiFi, olvidá la red y volvé a conectarte.",
            "Paso 5: Verificá si otros equipos de la oficina tienen el mismo problema."
        ]
    },
    "3": {
        "problema": "Impresora no funciona",
        "prioridad_critica": False,
        "solucion": [
            "Paso 1: Verificá que la impresora esté encendida y con papel.",
            "Paso 2: Revisá que el cable USB o de red esté bien conectado.",
            "Paso 3: Andá a Dispositivos e impresoras → cancelá todos los trabajos pendientes.",
            "Paso 4: Reiniciá el servicio: Inicio → Ejecutar → services.msc → Cola de impresión.",
            "Paso 5: Si persiste, desinstalá y reinstalá el controlador."
        ]
    },
    "4": {
        "problema": "Sistema caído / no responde",
        "prioridad_critica": True,
        "solucion": [
            "Paso 1: Esperá 2 minutos y recargá la página (F5).",
            "Paso 2: Limpiá el caché: Ctrl+Shift+Del → borrar caché y cookies.",
            "Paso 3: Probá con otro navegador (Chrome, Edge o Firefox).",
            "Paso 4: Verificá el estado del sistema en status.sumed.com.ar.",
            "Paso 5: Si otros compañeros tienen el mismo problema, es un corte general."
        ]
    }
}

# ── FUNCIONES AUXILIARES ─────────────────────────────────────

def escribir_lento(texto, demora=0.03):
    """Imprime el texto letra por letra para simular que el bot escribe."""
    for letra in texto:
        print(letra, end="", flush=True)
        time.sleep(demora)
    print()

def separador():
    print("-" * 50)

def bot_dice(mensaje):
    """Muestra un mensaje del bot con el prefijo [BOT]."""
    print()
    escribir_lento(f"[BOT] {mensaje}")

def generar_ticket():
    """Genera un número de ticket aleatorio."""
    numero = random.randint(10000, 99999)
    return f"TKT-{numero}"

def mostrar_menu():
    """Muestra el menú de problemas disponibles."""
    print()
    print("  ┌─────────────────────────────────────────┐")
    print("  │         PROBLEMAS FRECUENTES            │")
    print("  ├─────────────────────────────────────────┤")
    for clave, datos in BASE_DE_DATOS.items():
        print(f"  │  {clave}. {datos['problema']:<38}│")
    print("  └─────────────────────────────────────────┘")

def mostrar_solucion(opcion):
    """Muestra los pasos de solución para el problema elegido."""
    problema = BASE_DE_DATOS[opcion]
    bot_dice(f"Voy a ayudarte con: {problema['problema']}")
    print()
    separador()
    for paso in problema["solucion"]:
        print(f"  {paso}")
        time.sleep(0.3)
    separador()

def escalar_a_nivel2(opcion, nombre):
    """
    Genera el ticket y muestra el mensaje de escalado.
    Si el problema es de prioridad crítica (internet o sistema caído),
    el ticket se genera como CRÍTICO y el tiempo de respuesta es menor.
    """
    ticket = generar_ticket()
    datos = BASE_DE_DATOS[opcion]
    problema = datos["problema"]
    es_critico = datos["prioridad_critica"]

    # Definir prioridad y tiempo de respuesta según el problema
    if es_critico:
        prioridad = "!! CRITICA !!"
        tiempo_respuesta = "10 minutos hábiles"
        etiqueta = "*** TICKET CRÍTICO – ATENCIÓN INMEDIATA ***"
    else:
        prioridad = "Media"
        tiempo_respuesta = "30 minutos hábiles"
        etiqueta = "*** TICKET GENERADO – ESCALADO A NIVEL 2 ***"

    print()
    separador()
    print(f"  {etiqueta}")
    separador()
    print(f"  N° Ticket  : {ticket}")
    print(f"  Usuario    : {nombre if nombre else 'No identificado'}")
    print(f"  Problema   : {problema}")
    print(f"  Estado     : Escalado a Técnico Nivel 2")
    print(f"  Prioridad  : {prioridad}")
    separador()

    if es_critico:
        bot_dice("ATENCIÓN: Este problema afecta la operación de Sumed.")
        bot_dice("El ticket fue marcado como CRÍTICO.")

    bot_dice("Un técnico especializado revisará tu caso.")
    bot_dice(f"Se comunicará con vos en los próximos {tiempo_respuesta}.")
    bot_dice(f"Guardá el número de ticket: {ticket}")

def pedir_opcion_menu():
    """
    Pide al usuario que elija una opción del menú.
    Valida que sea un número entre 1 y 4.
    Si no lo es, muestra un error y vuelve a pedir.
    """
    opciones_validas = list(BASE_DE_DATOS.keys())
    while True:
        try:
            opcion = input("\n  Tu elección: ").strip()
            if opcion in opciones_validas:
                return opcion
            else:
                print(f"  [ERROR] Ingresá un número entre 1 y {len(opciones_validas)}.")
        except Exception:
            print("  [ERROR] Entrada no válida, intentá de nuevo.")

def pedir_confirmacion():
    """
    Pide al usuario que responda S o N.
    Valida la entrada y vuelve a pedir si no es válida.
    """
    while True:
        respuesta = input("\n  Tu respuesta (S/N): ").strip().upper()
        if respuesta in ["S", "N", "SI", "SÍ", "NO"]:
            return respuesta
        else:
            print("  [ERROR] Escribí S para Sí o N para No.")

def pedir_otro_problema():
    """
    Pregunta al usuario si tiene otro problema para resolver.
    Valida la entrada y vuelve a pedir si no es válida.
    """
    while True:
        respuesta = input("\n  Tu respuesta (S/N): ").strip().upper()
        if respuesta in ["S", "N", "SI", "SÍ", "NO"]:
            return respuesta
        else:
            print("  [ERROR] Escribí S para Sí o N para No.")

# ── FUNCIÓN PRINCIPAL – MÁQUINA DE ESTADOS ───────────────────

def iniciar_bot():
    """
    Función principal del bot.
    Controla el flujo completo usando la variable 'estado'.

    Estados posibles:
      esperando_inicio       → el bot espera que el usuario escriba algo
      esperando_seleccion    → el usuario debe elegir un problema del menú
      esperando_confirmacion → el usuario confirma si se resolvió o no
      finalizado             → caso cerrado correctamente
      escalado               → caso escalado a Nivel 2
      continuar              → el bot pregunta si hay otro problema
      fin_sesion             → el usuario no tiene más problemas, se cierra
    """

    # Pantalla de bienvenida
    print()
    print("=" * 50)
    print("   SUMED – SOPORTE TÉCNICO NIVEL 1")
    print("   Sistema de atención automatizada")
    print("=" * 50)

    nombre = ""

    # ── ESTADO 1: esperando_inicio ──────────────────
    estado = "esperando_inicio"
    bot_dice("¡Hola! Escribí cualquier mensaje para comenzar.")

    while estado == "esperando_inicio":
        mensaje = input("\n  Vos: ").strip()
        if mensaje == "":
            print("  [ERROR] Por favor escribí algo para continuar.")
        else:
            estado = "esperando_seleccion"

    # ── LOOP PRINCIPAL: permite atender varios problemas ────────
    # El bot vuelve al menú cada vez que el usuario quiere
    # resolver otro problema, sin necesidad de reiniciar.

    while estado != "fin_sesion":

        # ── ESTADO 2: esperando_seleccion ───────────────
        if estado == "esperando_seleccion":
            bot_dice("¡Bienvenido al soporte técnico de Sumed!")
            bot_dice("¿Con cuál de estos problemas puedo ayudarte?")
            mostrar_menu()

            opcion = pedir_opcion_menu()
            estado = "esperando_confirmacion"

        # ── ESTADO 3: esperando_confirmacion ────────────
        if estado == "esperando_confirmacion":
            mostrar_solucion(opcion)
            bot_dice("¿Pudiste resolver el problema con estos pasos?")
            bot_dice("Escribí S para Sí o N para No.")

            respuesta = pedir_confirmacion()

            if respuesta in ["S", "SI", "SÍ"]:
                estado = "finalizado"
            else:
                estado = "escalado"

        # ── ESTADO 4a: finalizado ────────────────────────
        if estado == "finalizado":
            print()
            separador()
            print("  ✓ CASO CERRADO EXITOSAMENTE")
            separador()
            bot_dice("¡Perfecto! Nos alegra que hayas podido resolverlo.")
            bot_dice("El caso quedó registrado como CERRADO en el sistema.")
            estado = "continuar"

        # ── ESTADO 4b: escalado ──────────────────────────
        elif estado == "escalado":
            escalar_a_nivel2(opcion, nombre)
            estado = "continuar"

        # ── ESTADO 5: continuar ──────────────────────────
        # Después de resolver o escalar, pregunta si hay otro problema.
        if estado == "continuar":
            bot_dice("¿Tenés algún otro problema con el que pueda ayudarte?")
            bot_dice("Escribí S para Sí o N para No.")

            otra_vez = pedir_otro_problema()

            if otra_vez in ["S", "SI", "SÍ"]:
                estado = "esperando_seleccion"
            else:
                estado = "fin_sesion"

    # ── ESTADO 6: fin_sesion ─────────────────────────────
    bot_dice("¡Gracias por contactar al soporte técnico de Sumed!")
    bot_dice("Que tengas un buen día. ¡Hasta luego!")
    print()
    print("=" * 50)
    print("   Fin de la sesión – Sumed Soporte Técnico")
    print("=" * 50)
    print()


# ── PUNTO DE ENTRADA ─────────────────────────────────────────
if __name__ == "__main__":
    iniciar_bot()
