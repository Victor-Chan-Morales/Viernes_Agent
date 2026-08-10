from __future__ import annotations


def analizar_requisitos(caso: str) -> dict:
    
    if not caso or not caso.strip():
        return {"error": "El caso esta vacio. No se puede analizar."}

    texto = caso.strip()
    lineas = [l.strip("-• \t") for l in texto.replace(".", ".\n").split("\n") if l.strip()]

    palabras_actor = ["usuario", "cliente", "admin", "administrador",
                       "estudiante", "profesor", "vendedor", "empleado",
                       "sistema", "operador"]
    palabras_dato = ["nombre", "correo", "email", "precio", "fecha",
                      "cantidad", "id", "codigo", "direccion", "telefono",
                      "monto", "stock", "usuario", "contraseña"]

    actores = sorted({p for p in palabras_actor if p in texto.lower()})
    datos = sorted({p for p in palabras_dato if p in texto.lower()})

    ambiguedades = []
    disparadores_ambiguos = ["sistema de", "algo", "etc", "y otras cosas",
                              "lo que se necesite", "varias funciones"]
    for disparador in disparadores_ambiguos:
        if disparador in texto.lower():
            ambiguedades.append(
                f"La frase contiene '{disparador}', lo cual sugiere que "
                "el alcance no esta completamente definido."
            )

    if len(lineas) <= 1:
        ambiguedades.append(
            "El caso es muy breve (una sola idea); probablemente falten "
            "reglas de negocio o restricciones explicitas."
        )

    restricciones = []
    if "no debe" in texto.lower() or "solo" in texto.lower():
        restricciones.append(
            "Se detectaron posibles restricciones explicitas en el texto "
            "(revisar frases con 'no debe' o 'solo')."
        )

    return {
        "requisitos": lineas,
        "actores": actores if actores else ["No se identificaron actores explicitos"],
        "datos": datos if datos else ["No se identificaron datos explicitos"],
        "restricciones": restricciones if restricciones else ["No se detectaron restricciones explicitas"],
        "ambiguedades": ambiguedades if ambiguedades else ["No se detectaron ambiguedades evidentes"],
    }


def revisar_codigo(codigo: str) -> dict:
    if not codigo or not codigo.strip():
        return {"error": "El codigo esta vacio o incompleto. No se puede revisar."}

    lineas = codigo.strip().split("\n")
    hallazgos = []

    # Funciones extensas (heuristica: mas de 25 lineas entre defs)
    total_lineas_funcion = 0
    dentro_funcion = False
    for linea in lineas:
        if linea.strip().startswith(("def ", "function ")):
            if dentro_funcion and total_lineas_funcion > 25:
                hallazgos.append(
                    f"Se detecto una funcion con aproximadamente "
                    f"{total_lineas_funcion} lineas; considera dividirla."
                )
            dentro_funcion = True
            total_lineas_funcion = 0
        elif dentro_funcion:
            total_lineas_funcion += 1

    # Nombres poco claros (una o dos letras, fuera de indices comunes)
    import re
    nombres_cortos = set(re.findall(r"\b([a-zA-Z])\s*=", codigo))
    nombres_cortos -= {"i", "j", "k", "x", "y", "z"}  # convencionales en loops/matematica
    if nombres_cortos:
        hallazgos.append(
            f"Se encontraron variables con nombres de una sola letra "
            f"({', '.join(sorted(nombres_cortos))}); usa nombres descriptivos."
        )

    # Duplicacion simple: lineas no vacias repetidas
    lineas_no_vacias = [l.strip() for l in lineas if l.strip()]
    repetidas = {l for l in lineas_no_vacias if lineas_no_vacias.count(l) > 1 and len(l) > 15}
    if repetidas:
        hallazgos.append(
            "Se detectaron lineas de codigo repetidas identicas; podria "
            "indicar duplicacion de logica que conviene extraer a una funcion."
        )

    # Manejo de errores
    if "try" not in codigo and "except" not in codigo and "catch" not in codigo:
        hallazgos.append(
            "No se detecto manejo de errores (try/except o try/catch); "
            "evalua si el fragmento necesita validaciones o control de excepciones."
        )

    # Validaciones de entrada
    if "def " in codigo and "if " not in codigo:
        hallazgos.append(
            "La funcion no parece validar sus parametros de entrada "
            "(no se encontraron condicionales 'if')."
        )

    if not hallazgos:
        hallazgos.append(
            "No se detectaron problemas evidentes con las heuristicas "
            "locales; aun asi, revisa manualmente la logica de negocio."
        )

    return {
        "lineas_totales": len(lineas),
        "hallazgos": hallazgos,
    }


def generar_pruebas(funcionalidad: str) -> dict:
    if not funcionalidad or not funcionalidad.strip():
        return {"error": "La funcionalidad esta vacia o es ambigua. Especifica que se debe probar."}

    f = funcionalidad.strip()

    return {
        "funcionalidad": f,
        "caso_correcto": {
            "descripcion": f"Ejecutar '{f}' con datos validos y completos.",
            "resultado_esperado": "La operacion se completa sin errores y el estado del sistema refleja el cambio esperado.",
        },
        "caso_incorrecto": {
            "descripcion": f"Ejecutar '{f}' con datos invalidos o faltantes (por ejemplo, un campo obligatorio vacio).",
            "resultado_esperado": "El sistema rechaza la operacion y devuelve un mensaje de error claro, sin modificar datos.",
        },
        "caso_limite": {
            "descripcion": f"Ejecutar '{f}' en un valor frontera (minimo, maximo, vacio, duplicado o justo en el limite permitido).",
            "resultado_esperado": "El sistema maneja el limite de forma explicita y documentada, sin comportamiento indefinido.",
        },
    }
