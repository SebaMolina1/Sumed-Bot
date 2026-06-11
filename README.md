Sumed – Bot de Soporte Técnico Nivel 1

Materia: Organización Empresarial
Alumno: Molina, Sebastian
Programa: Tecnicatura Universitaria en Programación a Distancia – UTN
Fecha: Junio 2026


Descripción del proyecto

Este proyecto automatiza el proceso de Soporte Técnico Nivel 1 de la empresa Sumed S.A., distribuidora de fármacos e insumos a farmacias. El bot atiende los problemas técnicos más frecuentes de los empleados, da soluciones paso a paso y, si no puede resolver el problema, genera un ticket y escala el caso a un técnico humano (Nivel 2).

El proceso fue modelado con metodología BPMN 2.0 y luego implementado como simulador en Python para consola.


Archivos del repositorio

ArchivoDescripciónMolina_Sebastian_Bot.pyCódigo principal del bot en PythonSumed_BaseDatos.xlsxBase de datos simulada con problemas, tickets y diccionario de datosBPMN_Sumed_SoporteTecnico.pngDiagrama BPMN 2.0 del procesoREADME.mdEste archivo


Cómo ejecutar el bot

Requisitos


Python 3.x instalado (descargar acá)
No requiere librerías externas


Pasos


Descargá o cloná este repositorio
Abrí una terminal en la carpeta del proyecto
Ejecutá el siguiente comando:


bashpython Molina_Sebastian_Bot.py


Flujo del bot

Usuario escribe cualquier mensaje
        ↓
Bot saluda y muestra menú de problemas
        ↓
Usuario elige: 1. Contraseña  2. Internet  3. Impresora  4. Sistema
        ↓
Bot da la solución paso a paso (consultando BASE_DE_DATOS)
        ↓
Bot pregunta: ¿Se resolvió? (S/N)
        ↓
   Sí → Cierra el caso        No → Genera ticket y escala a Nivel 2
                                   (Internet y Sistema → Prioridad CRÍTICA)
        ↓
Bot pregunta si hay otro problema → vuelve al menú o se despide


Problemas que resuelve

OpciónProblemaPrioridad si no se resuelve1Contraseña olvidadaMedia2Sin conexión a internetCRÍTICA3Impresora no funcionaMedia4Sistema caído / no respondeCRÍTICA


Tecnologías utilizadas


Lenguaje: Python 3
Plataforma: Consola / Terminal
Base de datos: Diccionario Python + archivo Excel simulado (openpyxl)
Herramienta de modelado: draw.io (BPMN 2.0)
IA utilizada en el desarrollo: Claude (Anthropic) – para asistencia en diseño del flujo, código y documentación



Estructura del código

El bot implementa una Máquina de Estados con los siguientes estados:

EstadoDescripciónesperando_inicioEspera que el usuario escriba para activar el botesperando_seleccionMuestra el menú y espera que el usuario elijaesperando_confirmacionEspera que el usuario confirme si se resolviófinalizadoEl caso se cerró exitosamenteescaladoEl caso fue escalado a Nivel 2 con ticketcontinuarPregunta si hay otro problemafin_sesionEl usuario no tiene más problemas, se cierra el bot.
