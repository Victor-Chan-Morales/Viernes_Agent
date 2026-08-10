import os
import agente
import re

def crear_archivo(ruta, contenido):
    os.makedirs(os.path.dirname(ruta), exist_ok=True)
    with open(ruta, "w", encoding="utf-8") as f:
        f.write(contenido)

def main():
    print("Iniciando generacion con el agente...")
    c = agente.crear_cliente()
    chat = agente.crear_chat(c)

    prompt_base = "La universidad organiza un evento de tipo hackathon donde participaran equipos de desarrollo. EL sistema web necesita administrar equipos, mentores, desafios, entregas de proyectos, y evaluaciones realizadas por jueces ademas desea incorporar un agente de IA que apoye a participantes y organizadores."
    
    print("Analizando requisitos (evidencias)...")
    res_analisis = agente.enviar_mensaje(chat, f"Analiza los siguientes requisitos y genera un analisis detallado usando tus herramientas de analisis: {prompt_base}")
    
    print("Creando plan de trabajo (evidencias)...")
    res_plan = agente.enviar_mensaje(chat, "Basado en el analisis, genera un plan de trabajo estructurado paso a paso en formato Markdown.")
    
    print("Creando codigo fuente...")
    res_codigo_md = agente.enviar_mensaje(chat, "Genera el codigo fuente en un solo archivo de backend (Python con FastAPI o Flask) que implemente la estructura de clases, modelos de datos y rutas basicas de las entidades mencionadas. Devuelve SOLO el codigo, encerrado en un bloque de codigo markdown.")
    
    codigo_limpio = res_codigo_md
    match = re.search(r"```python(.*?)```", res_codigo_md, re.DOTALL)
    if match:
        codigo_limpio = match.group(1).strip()
    elif res_codigo_md.startswith("```"):
        codigo_limpio = "\n".join(res_codigo_md.split("\n")[1:-1])

    print("Revisando codigo (evidencias)...")
    res_revision = agente.enviar_mensaje(chat, f"Usa tus herramientas para revisar este codigo y sugiere mejoras o emite un reporte:\n\n{codigo_limpio}")
    
    print("Creando README.md...")
    res_readme = agente.enviar_mensaje(chat, "Genera un archivo README.md completo para el proyecto, detallando de que trata, como funciona y como ejecutarlo.")
    
    print("Creando checklist.md...")
    res_checklist = agente.enviar_mensaje(chat, "Genera un archivo checklist.md para los desarrolladores y jueces con los puntos tecnicos y de evaluacion a cumplir.")
    
    print("Creando decisiones.md...")
    res_decisiones = agente.enviar_mensaje(chat, "Genera un documento decisiones.md justificando las decisiones de arquitectura, tecnologias sugeridas y diseo de la integracion con la IA.")

    # Guardar en la carpeta Hackathon_Solucion
    base_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "Hackathon_Solucion")
    
    crear_archivo(os.path.join(base_dir, "evidencias", "analisis_agente.md"), res_analisis)
    crear_archivo(os.path.join(base_dir, "evidencias", "plan_trabajo.md"), res_plan)
    crear_archivo(os.path.join(base_dir, "evidencias", "revision_codigo.md"), res_revision)
    crear_archivo(os.path.join(base_dir, "src", "app.py"), codigo_limpio)
    crear_archivo(os.path.join(base_dir, "README.md"), res_readme)
    crear_archivo(os.path.join(base_dir, "checklist.md"), res_checklist)
    crear_archivo(os.path.join(base_dir, "decisiones.md"), res_decisiones)
    
    print("¡Generacion completada!")

if __name__ == "__main__":
    main()
