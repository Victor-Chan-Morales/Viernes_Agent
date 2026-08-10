Hola. He intentado procesar los requisitos con la herramienta de análisis, pero se presentó un inconveniente técnico temporal con la misma. No te preocupes, he realizado un análisis detallado de forma manual para que podamos avanzar con paso firme.

Aquí tienes el análisis inicial del sistema de gestión de la Hackathon:

### 1. Actores Identificados
*   **Organizadores:** Administran el evento, crean desafíos, asignan mentores y configuran parámetros.
*   **Participantes (agrupados en Equipos):** Se registran, seleccionan desafíos y realizan las entregas de sus proyectos.
*   **Mentores:** Guían a los equipos asignados.
*   **Jueces:** Evalúan las entregas de los proyectos basándose en criterios específicos.
*   **Agente de IA:** Actor de soporte que asiste tanto a participantes (ej. dudas técnicas, ideas) como a organizadores (ej. resúmenes, estadísticas).

### 2. Entidades de Datos Principales
*   **Equipo:** ID, Nombre, Integrantes (lista de estudiantes), Mentor asignado, Desafío seleccionado.
*   **Mentor:** ID, Nombre, Especialidad/Área de conocimiento, Equipos asignados.
*   **Desafío:** ID, Título, Descripción, Requisitos, Criterios de aceptación.
*   **Entrega de Proyecto:** ID, Equipo, Desafío, URL del repositorio (GitHub/GitLab), Documentación, Fecha y hora de entrega.
*   **Evaluación:** ID, Juez, Entrega, Criterios (Puntajes individuales), Comentarios, Puntaje Total.

---

### 3. Ambigüedades y Preguntas Clave (Necesitamos aclarar esto antes de codificar)
Para no asumir reglas de negocio incorrectas, por favor ayúdame a resolver las siguientes dudas:
1.  **Reglas de Equipos:** ¿Existe un límite de integrantes por equipo (ej. mínimo 2, máximo 5)? ¿Un estudiante puede pertenecer a más de un equipo?
2.  **Relación Mentor-Equipo:** ¿Los mentores se asignan automáticamente por afinidad de tecnologías, o los organizadores los asignan manualmente?
3.  **Evaluaciones de Jueces:** ¿Cuáles son los criterios de evaluación? (ej. Originalidad, Viabilidad Técnica, Presentación) ¿La escala de puntuación es de 1 a 5, de 1 a 100, etc.?
4.  **El Agente de IA:** ¿Qué alcance exacto esperas que tenga? (ej. ¿Un chatbot que responde dudas sobre las bases del evento, un recomendador de tecnologías para los desafíos, o un asistente que ayuda a los jueces a resumir las entregas?).

---

### 4. Propuesta de Plan de Trabajo
Una vez aclaremos las dudas anteriores, te sugiero seguir este orden de desarrollo:
*   **Paso 1:** Definición del Modelo de Datos (Base de datos relacional o no relacional según prefieras).
*   **Paso 2:** Implementación del módulo de **Equipos y Mentores** (CRUD básico y asignaciones).
*   **Paso 3:** Implementación del módulo de **Desafíos y Entregas** (con validaciones de fecha límite).
*   **Paso 4:** Implementación del módulo de **Evaluaciones** (cálculo de promedios de jueces).
*   **Paso 5:** Integración del **Agente de IA** (diseño del prompt y conexión con API de LLM).
*   **Paso 6:** Pruebas de extremo a extremo.

¿Qué opinas de este análisis y del plan de trabajo? Cuéntame un poco sobre las preguntas del punto 3 para que podamos estructurar el primer paso.