import os

from dotenv import load_dotenv
from google import genai
from google.genai import types

from herramientas import analizar_requisitos, revisar_codigo, generar_pruebas
from instrucciones import Instrucciones_agente

# Modelos de Gemini a intentar, en orden. Esto evita que el agente se
# quede atascado si un modelo concreto no está disponible en la cuenta.
MODELOS = ["gemini-3.5-flash", "gemini-3.5-flash-lite"]
MODELO = MODELOS[0]

# Lista de herramientas que el agente puede usar. El SDK lee el nombre,
# los type hints y el docstring de cada funcion para armar el esquema
# que Gemini necesita (Automatic Function Calling). Cumple con la regla
# del laboratorio: "utilizar al menos tres herramientas mediante
# Function Calling".
HERRAMIENTAS = [analizar_requisitos, revisar_codigo, generar_pruebas]


def crear_cliente() -> genai.Client:
    """Crea y devuelve el cliente del SDK de Gemini, leyendo la clave
    desde la variable de entorno GEMINI_API_KEY (cargada desde .env).

    Lanza:
        RuntimeError si no encuentra la clave configurada.
    """
    load_dotenv()  # lee el archivo .env y carga sus variables
    clave = os.environ.get("GEMINI_API_KEY")

    if not clave:
        raise RuntimeError(
            "No se encontro GEMINI_API_KEY. Verifica que exista un "
            "archivo .env en la raiz del proyecto con la linea "
            "GEMINI_API_KEY=tu_clave_aqui"
        )

    # El cliente toma la clave automaticamente desde la variable de
    # entorno GEMINI_API_KEY, pero la pasamos explicita para dejar
    # clara la relacion causa-efecto (y facilitar el error temprano).
    return genai.Client(api_key=clave)


def crear_chat(cliente: genai.Client):
    """Crea una sesion de chat con las instrucciones y herramientas del
    agente ya configuradas. Si un modelo no está disponible, intenta con
    los siguientes hasta encontrar uno que funcione.
    """
    config = types.GenerateContentConfig(
        system_instruction=Instrucciones_agente,
        tools=HERRAMIENTAS,
        temperature=0.4,  # respuestas mas consistentes, menos creativas
    )

    errores = []
    for modelo in MODELOS:
        try:
            return cliente.chats.create(model=modelo, config=config)
        except Exception as exc:  # pragma: no cover - depende del entorno real
            errores.append((modelo, str(exc)))

    raise RuntimeError(
        "No se pudo crear el chat con ningun modelo disponible. "
        f"Errores: {errores}"
    )


def enviar_mensaje(chat, mensaje: str) -> str:
    """Envia un mensaje del usuario al agente y devuelve el texto de la
    respuesta final (despues de que el modelo haya usado las
    herramientas que haya necesitado).

    Lanza las excepciones tal cual las produzca el SDK; main.py es el
    responsable de capturarlas y mostrar un mensaje de error amigable
    (Fase 10).
    """
    if not mensaje or not mensaje.strip():
        raise ValueError("El mensaje esta vacio.")

    response = chat.send_message(mensaje)

    if not response or not response.text:
        raise RuntimeError(
            "El modelo devolvio una respuesta vacia. Intenta reformular "
            "tu mensaje."
        )

    return response.text


def enviar_mensaje_con_archivo(cliente: genai.Client, chat, mensaje: str, ruta_archivo: str) -> str:
    """Sube un archivo (PDF, imagen, .txt, etc.) a Gemini y lo envia junto
    con el mensaje del usuario, dentro de la misma sesion de chat.

    Usa la Files API del SDK: el archivo se sube una sola vez y Gemini lo
    procesa directamente (no hace falta que tu extraigas el texto a mano).
    Ideal para PDFs largos, como un enunciado de examen o un manual.

    Args:
        cliente: El cliente creado con crear_cliente().
        chat: La sesion de chat creada con crear_chat().
        mensaje: Instruccion o pregunta sobre el archivo.
        ruta_archivo: Ruta local al archivo (ej. "C:/.../enunciado.pdf").

    Lanza:
        FileNotFoundError si la ruta no existe.
        Cualquier excepcion que el SDK produzca al subir o procesar el
        archivo (main.py ya la captura de forma generica).
    """
    import os as _os
    from google.genai import types as _types

    if not _os.path.isfile(ruta_archivo):
        raise FileNotFoundError(f"No se encontro el archivo: {ruta_archivo}")

    archivo_subido = cliente.files.upload(file=ruta_archivo)

    response = chat.send_message([
        _types.Part(file_data=_types.FileData(file_uri=archivo_subido.uri)),
        mensaje,
    ])

    if not response or not response.text:
        raise RuntimeError(
            "El modelo devolvio una respuesta vacia al procesar el archivo."
        )

    return response.text
