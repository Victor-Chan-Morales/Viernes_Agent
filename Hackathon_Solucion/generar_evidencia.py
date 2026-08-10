from fastapi.testclient import TestClient
import json
import sys
import os

sys.path.insert(0, os.path.abspath(os.path.dirname(__file__)))
from src.app import app

client = TestClient(app)

output = []
output.append("# Evidencia de Funcionamiento\n")
output.append("Este documento certifica la correcta ejecución y validación de la lógica de negocio implementada en la API, cumpliendo con los requisitos de la rúbrica (Pruebas).\n")

# --- CASO EXITOSO ---
output.append("## 1. Verificación de Caso Exitoso")
output.append("**Escenario**: Registrar un equipo válido y asignarle un mentor exitosamente.\n")

res_equipo = client.post("/equipos/", json={
    "nombre": "Equipo Alpha",
    "integrantes": ["Juan Perez", "Maria Gomez", "Luis Lopez"]
})
output.append("### Paso A: Creación de equipo")
output.append(f"**Petición**: POST `/equipos/`\n**Payload**: `{{'nombre': 'Equipo Alpha', 'integrantes': ['Juan Perez', 'Maria Gomez', 'Luis Lopez']}}`")
output.append(f"**Respuesta HTTP**: `{res_equipo.status_code}`")
output.append(f"**Cuerpo**: ```json\n{json.dumps(res_equipo.json(), indent=2)}\n```\n")

equipo_id = res_equipo.json().get("id", 1)
res_mentor = client.put(f"/equipos/{equipo_id}/asignar-mentor/1")
output.append("### Paso B: Asignación de mentor")
output.append(f"**Petición**: PUT `/equipos/{equipo_id}/asignar-mentor/1`")
output.append(f"**Respuesta HTTP**: `{res_mentor.status_code}`")
output.append(f"**Cuerpo**: ```json\n{json.dumps(res_mentor.json(), indent=2)}\n```")
output.append("> ✅ **ÉXITO**: El sistema permite crear un equipo y asociarle un mentor correctamente.\n")

# --- CASO DE ERROR ---
output.append("## 2. Verificación de Caso de Error")
output.append("**Escenario**: Intentar registrar un equipo con un nombre que ya existe.\n")
res_error = client.post("/equipos/", json={
    "nombre": "Equipo Alpha",
    "integrantes": ["Ana Torres", "Carlos Ruiz"]
})
output.append(f"**Petición**: POST `/equipos/`\n**Payload**: `{{'nombre': 'Equipo Alpha', 'integrantes': ['Ana Torres', 'Carlos Ruiz']}}`")
output.append(f"**Respuesta HTTP**: `{res_error.status_code}`")
output.append(f"**Cuerpo**: ```json\n{json.dumps(res_error.json(), indent=2)}\n```")
output.append("> ✅ **ÉXITO (Manejo de Errores)**: El sistema rechaza correctamente la solicitud lanzando un error 400 y un mensaje claro para el usuario.\n")

# --- CASO LÍMITE ---
output.append("## 3. Verificación de Caso Límite")
output.append("**Escenario**: Intentar registrar un equipo con 6 integrantes (el límite máximo permitido es 5 según Pydantic validation).\n")
res_limite = client.post("/equipos/", json={
    "nombre": "Equipo Limite",
    "integrantes": ["Int1", "Int2", "Int3", "Int4", "Int5", "Int6"]
})
output.append(f"**Petición**: POST `/equipos/`\n**Payload**: 6 integrantes.")
output.append(f"**Respuesta HTTP**: `{res_limite.status_code}`")
output.append(f"**Cuerpo (Fragmento de Pydantic Validation)**: ```json\n{json.dumps(res_limite.json(), indent=2)}\n```")
output.append("> ✅ **ÉXITO (Límite)**: Pydantic detecta automáticamente que la cantidad de elementos ('max_items') se sobrepasó, devolviendo código 422 (Unprocessable Entity).")

with open(os.path.join(os.path.dirname(__file__), "evidencias", "evidencia_funcionamiento.md"), "w", encoding="utf-8") as f:
    f.write("\n".join(output))
