Aquí tienes el documento **`decisiones.md`**. Este archivo es de gran valor académico para tu proyecto, ya que justifica técnicamente el "porqué" de cada elección de diseño, demostrando criterio de ingeniería de software ante tus profesores o evaluadores.

---

```markdown
# 🧠 Documento de Decisiones de Arquitectura y Diseño (ADR)

Este documento detalla y justifica las decisiones de arquitectura, selección de tecnologías y el diseño de la integración con Inteligencia Artificial para el **Sistema de Gestión de Hackathon**.

---

## 1. Estilo Arquitectónico: Monolito Modular
Se ha seleccionado un enfoque de **Monolito Modular** en lugar de una arquitectura de microservicios.

### **Justificación:**
*   **Simplicidad y Velocidad de Desarrollo:** Una hackathon es un evento de corta duración. Un monolito modular permite desarrollar, probar y desplegar la aplicación rápidamente sin la sobrecarga operativa que implican los microservicios (redes, service discovery, consistencia eventual).
*   **Cohesión de Datos:** Las entidades (Equipos, Entregas, Evaluaciones) están altamente relacionadas. Mantenerlas en una sola base de datos relacional garantiza transaccionalidad (ACID) y evita problemas de sincronización de datos.
*   **Modularidad:** Aunque el código reside en un solo proyecto, se organiza en módulos claros (directorios separados para rutas, esquemas y servicios), lo que facilita una futura migración a microservicios si el tráfico del sistema lo requiere.

---

## 2. Tecnologías Sugeridas y Justificación

### **Backend: Python con FastAPI**
Se eligió **FastAPI** sobre alternativas como Django o Flask.
*   **Rendimiento:** Está construido sobre Starlette y Pydantic, lo que lo convierte en uno de los frameworks de Python más rápidos disponibles (rendimiento cercano a Node.js y Go).
*   **Tipado Estático y Validación:** Gracias a Pydantic, la validación de datos de entrada se realiza de forma automática en la capa de red, reduciendo drásticamente el código de validación manual.
*   **Documentación Interactiva:** Genera automáticamente la especificación OpenAPI (`/docs`), facilitando la integración inmediata con el equipo de frontend sin necesidad de escribir documentación externa (como Postman).
*   **Ecosistema de IA:** Python es el lenguaje líder en Inteligencia Artificial. Integrar SDKs de OpenAI, LangChain o Hugging Face es nativo y directo.

### **Base de Datos: Relacional (PostgreSQL / SQLite)**
Se prefiere una base de datos relacional sobre una NoSQL (como MongoDB).
*   **Integridad Referencial:** Es crítico asegurar que una evaluación pertenezca a una entrega real, y que una entrega pertenezca a un equipo registrado. Las llaves foráneas (`FOREIGN KEY`) garantizan esta consistencia de forma nativa.
*   **Consultas Complejas:** El cálculo de tablas de posiciones (Leaderboards) requiere agregaciones y ordenamientos (promedios de calificaciones por equipo), operaciones en las que las bases de datos relacionales son altamente eficientes.
*   *Nota:* Se sugiere **SQLite** para desarrollo local por su portabilidad (cero configuración) y **PostgreSQL** para el entorno de producción.

---

## 3. Diseño de la Integración con la IA

El sistema requiere un agente de IA que apoye a los participantes (ideas, dudas) y organizadores. Se proponen las siguientes decisiones de diseño:

### **A. Enfoque de Integración: API REST con Streaming Opcional**
*   **Decisión:** El backend actuará como un proxy seguro entre el cliente (frontend) y el proveedor de IA (ej. OpenAI API / Anthropic API).
*   **Justificación:** Nunca se deben exponer las API Keys de IA en el frontend por motivos de seguridad y costos. El backend interceptará las peticiones, inyectará el contexto del evento y firmará la solicitud de forma segura.

### **B. Arquitectura del Agente: Prompt System + RAG (Retrieval-Augmented Generation) Básico**
Para evitar que la IA invente información (alucinaciones) sobre las reglas de la hackathon o los desafíos, se utilizará un enfoque híbrido:
1.  **System Prompt Estricto:** Se le dará un rol claro al agente:
    > *"Eres el asistente oficial de la Hackathon Universitaria. Tu objetivo es guiar a los participantes usando únicamente la información provista sobre los desafíos y el reglamento. Si no sabes la respuesta, redirige al usuario con un organizador humano."*
2.  **Inyección de Contexto Dinámico (RAG):** Cuando un usuario pregunte sobre un desafío específico, el backend consultará la base de datos de `desafios`, extraerá el texto relevante y lo enviará junto con la pregunta del usuario al modelo de lenguaje.

### **C. Control de Costos y Abuso (Rate Limiting)**
*   **Decisión:** Implementar un limitador de peticiones (Rate Limiter) en el endpoint del chat de IA.
*   **Justificación:** Las APIs de LLMs tienen un costo por token. Un usuario malintencionado o un bucle infinito en el frontend podría agotar el presupuesto del evento rápidamente. Se limitará a un máximo de 10 consultas por minuto por equipo.
```

---

### **¿Qué opinas de estas decisiones de diseño?**
Este documento deja muy claro el camino a seguir. Si estás de acuerdo con la justificación de la IA, podemos proceder a escribir un **caso de prueba conceptual** o el **código para el endpoint del Agente de IA** utilizando un cliente simulado para que veas cómo estructurar el flujo de datos de la IA de forma segura. ¿Te gustaría avanzar con eso?