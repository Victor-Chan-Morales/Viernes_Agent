Aquí tienes un archivo **`README.md`** completo, estructurado y listo para ser agregado a la raíz de tu proyecto. Explica de forma clara el propósito del sistema, su arquitectura básica, cómo ponerlo en marcha y cómo interactuar con él.

---

```markdown
# 🏆 Sistema de Gestión de Hackathon - Backend API

Este proyecto es una API REST desarrollada con **FastAPI** diseñada para automatizar y administrar la logística de un evento de tipo Hackathon universitaria. El sistema permite gestionar de manera eficiente el ciclo de vida del evento: desde la conformación de equipos y asignación de mentores, hasta la entrega de proyectos, evaluación por parte de jueces y soporte mediante un agente de IA.

---

## 📌 Características Principales

*   **Gestión de Equipos:** Registro de equipos con validación de tamaño (mínimo 2, máximo 5 integrantes) y control de nombres duplicados.
*   **Asignación de Mentores:** Vinculación de mentores especializados a los equipos registrados.
*   **Gestión de Desafíos:** Publicación de retos técnicos por parte de los organizadores.
*   **Control de Entregas:** Registro de proyectos con validaciones estrictas (URLs válidas, prevención de entregas duplicadas para el mismo desafío).
*   **Evaluaciones de Jueces:** Calificación de proyectos basada en tres criterios clave (*Innovación*, *Calidad Técnica* e *Impacto*) con cálculo automático de promedios y prevención de doble voto por juez.
*   **Arquitectura Limpia:** Separación de esquemas de entrada/salida utilizando **Pydantic** y manejo semántico de errores HTTP.

---

## 🛠️ Requisitos Previos

Antes de comenzar, asegúrate de tener instalado en tu equipo:
*   [Python 3.9 o superior](https://www.python.org/downloads/)
*   `pip` (Administrador de paquetes de Python)

---

## 🚀 Instalación y Configuración

Sigue estos pasos para ejecutar el proyecto de forma local:

### 1. Clonar o crear el directorio del proyecto
Crea una carpeta para el proyecto y guarda el archivo del backend como `main.py`.

```bash
mkdir hackathon-backend
cd hackathon-backend
```

### 2. Crear y activar un entorno virtual (Recomendado)
Para mantener las dependencias aisladas:

*   **En Linux/macOS:**
    ```bash
    python3 -m venv venv
    source venv/bin/activate
    ```
*   **En Windows:**
    ```bash
    python -m venv venv
    venv\Scripts\activate
    ```

### 3. Instalar las dependencias
Instala FastAPI y Uvicorn (el servidor ASGI):

```bash
pip install fastapi uvicorn pydantic
```

---

## 💻 Ejecución del Servidor

Inicia el servidor de desarrollo con el siguiente comando:

```bash
uvicorn main:app --reload
```

El servidor se iniciará en: [http://127.0.0.1:8000](http://127.0.0.1:8000)

---

## 📖 Documentación Interactiva (Swagger UI)

Una de las grandes ventajas de FastAPI es la generación automática de documentación. Con el servidor corriendo, puedes acceder a:

*   **Swagger UI (Recomendado):** [http://127.0.0.1:8000/docs](http://127.0.0.1:8000/docs) (Permite probar los endpoints directamente desde el navegador).
*   **ReDoc:** [http://127.0.0.1:8000/redoc](http://127.0.0.1:8000/redoc)

---

## 🗺️ Resumen de Endpoints Principales

| Método | Ruta | Descripción |
| :--- | :--- | :--- |
| `GET` | `/` | Mensaje de bienvenida al sistema. |
| `POST` | `/equipos/` | Registra un nuevo equipo (2-5 integrantes). |
| `GET` | `/equipos/` | Lista todos los equipos registrados. |
| `PUT` | `/equipos/{equipo_id}/asignar-mentor/{mentor_id}` | Asigna un mentor a un equipo específico. |
| `GET` | `/desafios/` | Lista los desafíos disponibles para la hackathon. |
| `POST` | `/desafios/` | Crea un nuevo desafío (Solo Organizadores). |
| `POST` | `/entregas/` | Registra la entrega del proyecto de un equipo. |
| `POST` | `/evaluaciones/` | Permite a un juez calificar una entrega (escala 1-5). |

---

## 🧠 Próxima Fase: Integración del Agente de IA

El sistema está preparado para incorporar un **Agente de IA** en la siguiente fase de desarrollo. Este agente tendrá como objetivos:
1.  **Soporte a Participantes:** Responder dudas sobre las bases del evento, sugerir arquitecturas de software y tecnologías según el desafío seleccionado.
2.  **Soporte a Organizadores:** Generar resúmenes ejecutivos de los proyectos entregados para facilitar la preselección.
```

---

### **Siguiente Paso Sugerido**
Ahora que tenemos el backend base y su documentación listos, ¿te gustaría que **generemos los casos de prueba unitarios** para validar que las reglas de negocio (como el límite de integrantes o la no duplicidad de evaluaciones) funcionen a la perfección?