import sys

from agente import crear_cliente, crear_chat, enviar_mensaje, enviar_mensaje_con_archivo
from instrucciones import NOMBRE_AGENTE
from mensajes import mostrar_mensaje_bienvenida


def mostrar_ayuda() -> None:
    print("Comandos disponibles:")
    print("  /archivo <ruta> <pregunta>  -> analiza un archivo adjunto")
    print("  /ayuda                      -> muestra esta ayuda")
    print("  salir / exit / quit        -> termina el agente")


def iniciar() -> None:
    print(f"=== {NOMBRE_AGENTE} — agente de apoyo para desarrollo de software ===")
    print(mostrar_mensaje_bienvenida(NOMBRE_AGENTE))
    print("Escribe tu caso, pega codigo, o pide casos de prueba.")
    print("Para adjuntar un documento (PDF, imagen, txt): /archivo <ruta> <tu pregunta>")
    print("Ejemplo: /archivo C:\\casos\\enunciado.pdf Analiza los requisitos de este caso")
    print("Escribe 'salir' para terminar.\n")

    try:
        cliente = crear_cliente()
        chat = crear_chat(cliente)
    except RuntimeError as e:
        print(f"[ERROR DE CONFIGURACION] {e}")
        sys.exit(1)
    except Exception as e:
        print(f"[ERROR INESPERADO AL INICIAR] {e}")
        sys.exit(1)

    while True:
        try:
            mensaje = input("Tu: ").strip()
        except (EOFError, KeyboardInterrupt):
            print("\nSaliendo del agente. ¡Éxitos en el parcial!")
            break

        if mensaje.lower() in {"salir", "exit", "quit"}:
            print("Saliendo del agente. ¡Éxitos en el parcial!")
            break

        if mensaje.startswith("/ayuda"):
            mostrar_ayuda()
            print()
            continue

        if not mensaje:
            print(f"{NOMBRE_AGENTE}: Escribe algo antes de enviar (mensaje vacio).\n")
            continue

        try:
            if mensaje.startswith("/archivo "):
             
                resto = mensaje[len("/archivo "):].strip()
                partes = resto.split(" ", 1)
                if len(partes) < 2:
                    print(f"{NOMBRE_AGENTE}: Falta la pregunta. Formato: "
                          f"/archivo <ruta> <tu pregunta>\n")
                    continue
                ruta_archivo, pregunta = partes[0], partes[1]
                respuesta = enviar_mensaje_con_archivo(cliente, chat, pregunta, ruta_archivo)
                print(f"\n{NOMBRE_AGENTE}: {respuesta}\n")
                continue

            respuesta = enviar_mensaje(chat, mensaje)
            print(f"\n{NOMBRE_AGENTE}: {respuesta}\n")

        except FileNotFoundError as e:
            print(f"[ARCHIVO NO ENCONTRADO] {e}\n")

        except ValueError as e:
            
            print(f"[ENTRADA INVALIDA] {e}\n")

        except RuntimeError as e:
            # Respuesta vacia u otro problema controlado dentro de agente.py
            print(f"[SIN RESPUESTA] {e}\n")

        except Exception as e:
            
            texto_error = str(e)

            if "429" in texto_error or "quota" in texto_error.lower():
                print("[CUOTA AGOTADA] Se alcanzo el limite de uso de la API. "
                      "Espera unos minutos o revisa tu plan en Google AI Studio.\n")
            elif "401" in texto_error or "403" in texto_error or "API key" in texto_error:
                print("[CLAVE INVALIDA] La API key parece invalida o sin permisos. "
                      "Verifica el archivo .env.\n")
            elif "connection" in texto_error.lower() or "timeout" in texto_error.lower():
                print("[ERROR DE CONEXION] No se pudo contactar a la API de Gemini. "
                      "Revisa tu conexion a internet e intenta de nuevo.\n")
            else:
                print(f"[ERROR] Ocurrio un problema (posiblemente dentro de una "
                      f"herramienta): {texto_error}\n")


if __name__ == "__main__":
    iniciar()
