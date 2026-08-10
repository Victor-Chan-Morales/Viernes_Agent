Aquí tienes la propuesta de **Plan de Trabajo Estructurado** para el desarrollo del sistema web de la Hackathon. 

Para poder diseñar este plan de forma realista, he definido una serie de **supuestos iniciales** basados en las prácticas comunes de este tipo de proyectos académicos. Si alguno de estos supuestos no coincide con lo que necesitas, dímelo y lo ajustamos de inmediato.

---

### **Supuestos Iniciales de Diseño**
1. **Equipos:** Tendrán un tamaño de entre 2 y 5 integrantes. Un estudiante solo puede pertenecer a un equipo a la vez.
2. **Mentores:** La asignación de mentores a los equipos será manual por parte de los organizadores.
3. **Evaluación:** Los jueces calificarán cada entrega usando una escala de 1 a 5 en tres criterios fijos: *Innovación*, *Calidad Técnica* e *Impacto*.
4. **Agente de IA:** Será un asistente conversacional integrado en la plataforma que ayudará a los participantes a refinar sus ideas de proyecto basándose en los desafíos y responderá preguntas sobre las reglas del evento.
5. **Tecnología Sugerida:** Backend en Node.js (Express) o Python (FastAPI) con base de datos relacional (como PostgreSQL o SQLite) por su facilidad para manejar relaciones complejas.

---

# **Plan de Trabajo: Sistema de Gestión de Hackathon**

## **Fase 1: Diseño de Base de Datos y Configuración Inicial**
* **Objetivo:** Establecer los cimientos del proyecto y el esquema de datos que garantice la integridad de la información.
* **Tareas:**
    1. Diseñar el diagrama Entidad-Relación (Tablas: `Usuarios`, `Equipos`, `Mentores`, `Desafios`, `Entregas`, `Evaluaciones`).
    2. Configurar el entorno de desarrollo (repositorio Git, inicialización del proyecto backend/frontend).
    3. Crear las migraciones o scripts de creación de tablas con sus respectivas llaves primarias y foráneas.
* **Entregable:** Script SQL de creación de base de datos o modelos ORM configurados.

---

## **Fase 2: Gestión de Equipos y Mentores**
* **Objetivo:** Permitir el registro de participantes, conformación de equipos y asignación de mentores.
* **Tareas:**
    1. Crear endpoints/vistas para el registro y gestión de `Equipos` (CRUD).
    2. Implementar validación: Un estudiante no puede registrarse en más de un equipo.
    3. Crear endpoints/vistas para la gestión de `Mentores`.
    4. Implementar la funcionalidad para que un organizador asigne un mentor a un equipo.
* **Entregable:** API o vistas funcionales para la administración de equipos y mentores.

---

## **Fase 3: Desafíos y Entregas de Proyectos**
* **Objetivo:** Publicar los retos de la hackathon y permitir a los equipos subir sus soluciones antes de la fecha límite.
* **Tareas:**
    1. Crear el módulo de `Desafios` (solo accesible para organizadores para crear/editar).
    2. Implementar la funcionalidad para que un equipo seleccione el desafío en el que competirá.
    3. Crear el formulario de `Entregas` (debe validar que el equipo pertenezca al evento y que no haya entregado previamente, a menos que sea una actualización permitida).
    4. Guardar metadatos de la entrega (URL de repositorio, descripción, timestamp).
* **Entregable:** Módulo de entregas con validación de tiempo y pertenencia de desafío.

---

## **Fase 4: Evaluaciones de Jueces**
* **Objetivo:** Permitir a los jueces calificar los proyectos entregados de manera estructurada.
* **Tareas:**
    1. Crear la interfaz/endpoints para que los jueces visualicen las entregas pendientes de evaluar.
    2. Diseñar el formulario de evaluación con los 3 criterios (escala 1-5) y un campo de comentarios.
    3. Implementar la lógica de negocio para calcular el promedio final de cada entrega de forma automática.
    4. Crear un endpoint de "Leaderboard" (tabla de posiciones) que ordene los equipos de mayor a menor puntaje.
* **Entregable:** Módulo de evaluación y tabla de posiciones en tiempo real.

---

## **Fase 5: Integración del Agente de IA**
* **Objetivo:** Incorporar el asistente inteligente para dar soporte interactivo a los usuarios.
* **Tareas:**
    1. Diseñar el prompt del sistema para el agente de IA (ej. "Eres un mentor experto en hackathons...").
    2. Crear un servicio en el backend que se conecte con la API del modelo de lenguaje (OpenAI, Anthropic, o un modelo local).
    3. Proveer al agente de contexto del evento (lista de desafíos activos y reglas generales).
    4. Crear la interfaz de chat en el frontend para que los participantes interactúen con el agente.
* **Entregable:** Chatbot funcional integrado que responde preguntas contextualizadas de la hackathon.

---

## **Fase 6: Pruebas y Despliegue**
* **Objetivo:** Asegurar que el sistema sea robusto, libre de fallos críticos y esté listo para producción.
* **Tareas:**
    1. Escribir pruebas unitarias para las validaciones críticas (ej. evitar que un juez evalúe dos veces la misma entrega, o que un equipo entregue fuera de plazo).
    2. Realizar pruebas de integración del flujo completo (Registro -> Selección de Desafío -> Entrega -> Evaluación -> Leaderboard).
    3. Despliegue de la aplicación (opcional, en entornos como Render, Railway o Vercel).
* **Entregable:** Suite de pruebas ejecutada con éxito y sistema listo para usar.

---

### **¿Cómo procedemos?**
Si estás de acuerdo con este plan y los supuestos, podemos empezar con el **Paso 1 (Diseño de la Base de Datos)**. ¿Qué base de datos y lenguaje de programación tienes pensado utilizar para este proyecto?