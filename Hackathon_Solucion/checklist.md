Aquí tienes el archivo **`checklist.md`** diseñado específicamente para coordinar el trabajo de los **desarrolladores** (asegurando la calidad técnica del código) y guiar a los **jueces** (garantizando una evaluación justa y estandarizada de los proyectos).

---

```markdown
# 📋 Lista de Chequeo (Checklist) - Hackathon

Este documento contiene los puntos de control técnicos que deben cumplir los **Desarrolladores** antes de liberar el software, y los criterios de evaluación que deben seguir los **Jueces** al calificar los proyectos.

---

## 💻 1. Checklist para Desarrolladores (Calidad Técnica del Backend)

Los desarrolladores deben asegurarse de que el sistema cumpla con las siguientes reglas de negocio y técnicos antes de dar por terminada cada funcionalidad:

### **A. Módulo de Equipos y Mentores**
- [ ] **Validación de Tamaño:** El sistema rechaza la creación de equipos con menos de 2 o más de 5 integrantes (`422 Unprocessable Entity`).
- [ ] **Nombres Únicos:** El sistema impide registrar un equipo con un nombre que ya existe (ignorando mayúsculas/minúsculas) devolviendo un error `400 Bad Request`.
- [ ] **Asignación de Mentores:** Solo se puede asignar un mentor si tanto el `equipo_id` como el `mentor_id` existen en el sistema; de lo contrario, devuelve `404 Not Found`.

### **B. Módulo de Entregas**
- [ ] **Validación de URL:** El campo `repo_url` debe ser una URL válida y bien estructurada (ej. usando el tipo `HttpUrl` de Pydantic).
- [ ] **Prevención de Duplicados:** Un equipo no puede realizar más de una entrega para el mismo desafío (`400 Bad Request`).
- [ ] **Existencia de Entidades:** El sistema valida que el equipo y el desafío existan antes de registrar la entrega.
- [ ] **Registro de Tiempo:** La fecha y hora de la entrega se guardan automáticamente en formato UTC (`timezone.utc`).

### **C. Módulo de Evaluaciones**
- [ ] **Límites de Calificación:** Las notas de *Innovación*, *Calidad Técnica* e *Impacto* están estrictamente limitadas al rango de 1 a 5.
- [ ] **Prevención de Doble Voto:** El sistema impide que un mismo juez califique la misma entrega más de una vez.
- [ ] **Cálculo de Promedio:** El puntaje promedio se calcula automáticamente en el backend y se redondea a dos decimales.

---

## ⚖️ 2. Checklist para Jueces (Criterios de Evaluación)

Los jueces deben evaluar cada proyecto entregado basándose en los siguientes tres criterios obligatorios. Cada criterio se califica en una escala de **1 a 5** (donde 1 es Deficiente y 5 es Excelente).

### **Criterio 1: Innovación y Creatividad (Peso: 33.3%)**
*   *¿La solución propone un enfoque original para resolver el desafío?*
*   *¿Se diferencia de las soluciones comerciales o comunes ya existentes?*
- [ ] **5 - Excelente:** Solución altamente disruptiva y original.
- [ ] **3 - Aceptable:** Solución funcional, pero utiliza un enfoque convencional.
- [ ] **1 - Deficiente:** Copia directa de un proyecto existente sin valor agregado.

### **Criterio 2: Calidad y Factibilidad Técnica (Peso: 33.3%)**
*   *¿El código en el repositorio de GitHub/GitLab es limpio, legible y está bien estructurado?*
*   *¿La arquitectura propuesta es viable y escalable para producción?*
- [ ] **5 - Excelente:** Repositorio impecable, con README claro, código limpio y arquitectura sólida.
- [ ] **3 - Aceptable:** El código funciona, pero carece de documentación o buenas prácticas de orden.
- [ ] **1 - Deficiente:** El código no compila/ejecuta, o el repositorio está vacío/inaccesible.

### **Criterio 3: Impacto y Viabilidad (Peso: 33.3%)**
*   *¿La solución realmente resuelve el problema planteado en el desafío?*
*   *¿Es realista su implementación en el mundo real?*
- [ ] **5 - Excelente:** Resuelve el problema por completo y tiene un modelo de adopción claro.
- [ ] **3 - Aceptable:** Resuelve el problema parcialmente o requiere demasiados recursos para ser viable.
- [ ] **1 - Deficiente:** No resuelve el desafío planteado o es totalmente inviable.

### **Reglas de Oro para Jueces:**
1.  **Comentarios Obligatorios:** Cualquier calificación individual menor o igual a **2** en algún criterio debe estar justificada con un comentario constructivo en el campo `comentarios`.
2.  **Imparcialidad:** Un juez no puede evaluar un equipo si tiene algún conflicto de interés (ej. haber sido su mentor).
```

---

### **¿Qué hacemos a continuación?**
Con este checklist y el README listos, el proyecto cuenta con una excelente base de ingeniería de software. ¿Te gustaría que pasemos a diseñar el **módulo del Agente de IA** (Fase 5 del plan de trabajo) para ver cómo conectar tu backend con un modelo de lenguaje?