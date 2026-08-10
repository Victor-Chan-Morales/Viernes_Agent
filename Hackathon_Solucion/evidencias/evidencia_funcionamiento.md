# Evidencia de Funcionamiento

Este documento certifica la correcta ejecución y validación de la lógica de negocio implementada en la API, cumpliendo con los requisitos de la rúbrica (Pruebas).

## 1. Verificación de Caso Exitoso
**Escenario**: Registrar un equipo válido y asignarle un mentor exitosamente.

### Paso A: Creación de equipo
**Petición**: POST `/equipos/`
**Payload**: `{'nombre': 'Equipo Alpha', 'integrantes': ['Juan Perez', 'Maria Gomez', 'Luis Lopez']}`
**Respuesta HTTP**: `201`
**Cuerpo**: ```json
{
  "id": 1,
  "nombre": "Equipo Alpha",
  "integrantes": [
    "Juan Perez",
    "Maria Gomez",
    "Luis Lopez"
  ],
  "mentor_id": null,
  "desafio_id": null
}
```

### Paso B: Asignación de mentor
**Petición**: PUT `/equipos/1/asignar-mentor/1`
**Respuesta HTTP**: `200`
**Cuerpo**: ```json
{
  "id": 1,
  "nombre": "Equipo Alpha",
  "integrantes": [
    "Juan Perez",
    "Maria Gomez",
    "Luis Lopez"
  ],
  "mentor_id": 1,
  "desafio_id": null
}
```
> ✅ **ÉXITO**: El sistema permite crear un equipo y asociarle un mentor correctamente.

## 2. Verificación de Caso de Error
**Escenario**: Intentar registrar un equipo con un nombre que ya existe.

**Petición**: POST `/equipos/`
**Payload**: `{'nombre': 'Equipo Alpha', 'integrantes': ['Ana Torres', 'Carlos Ruiz']}`
**Respuesta HTTP**: `400`
**Cuerpo**: ```json
{
  "detail": "Ya existe un equipo con el nombre 'Equipo Alpha'"
}
```
> ✅ **ÉXITO (Manejo de Errores)**: El sistema rechaza correctamente la solicitud lanzando un error 400 y un mensaje claro para el usuario.

## 3. Verificación de Caso Límite
**Escenario**: Intentar registrar un equipo con 6 integrantes (el límite máximo permitido es 5 según Pydantic validation).

**Petición**: POST `/equipos/`
**Payload**: 6 integrantes.
**Respuesta HTTP**: `422`
**Cuerpo (Fragmento de Pydantic Validation)**: ```json
{
  "detail": [
    {
      "type": "too_long",
      "loc": [
        "body",
        "integrantes"
      ],
      "msg": "List should have at most 5 items after validation, not 6",
      "input": [
        "Int1",
        "Int2",
        "Int3",
        "Int4",
        "Int5",
        "Int6"
      ],
      "ctx": {
        "field_type": "List",
        "max_length": 5,
        "actual_length": 6
      }
    }
  ]
}
```
> ✅ **ÉXITO (Límite)**: Pydantic detecta automáticamente que la cantidad de elementos ('max_items') se sobrepasó, devolviendo código 422 (Unprocessable Entity).