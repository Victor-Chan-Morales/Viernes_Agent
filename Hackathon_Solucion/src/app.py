from fastapi import FastAPI, HTTPException, status
from pydantic import BaseModel, Field
from typing import List, Optional
from datetime import datetime

app = FastAPI(
    title="Hackathon Management API",
    description="API básica para la gestión de equipos, mentores, desafíos, entregas y evaluaciones.",
    version="1.0.0"
)

# ==========================================
# 1. MODELOS DE DATOS (ESQUEMAS PYDANTIC)
# ==========================================

class Desafio(BaseModel):
    id: int
    titulo: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=10)

class DesafioCreate(BaseModel):
    titulo: str = Field(..., min_length=3, max_length=100)
    descripcion: str = Field(..., min_length=10)


class Mentor(BaseModel):
    id: int
    nombre: str = Field(..., min_length=2)
    especialidad: str


class EquipoCreate(BaseModel):
    nombre: str = Field(..., min_length=3, max_length=50)
    integrantes: List[str] = Field(..., min_items=2, max_items=5)

class Equipo(BaseModel):
    id: int
    nombre: str
    integrantes: List[str]
    mentor_id: Optional[int] = None
    desafio_id: Optional[int] = None


class EntregaCreate(BaseModel):
    equipo_id: int
    desafio_id: int
    repo_url: str
    descripcion: str

class Entrega(BaseModel):
    id: int
    equipo_id: int
    desafio_id: int
    repo_url: str
    descripcion: str
    fecha_entrega: datetime


class EvaluacionCreate(BaseModel):
    entrega_id: int
    juez_nombre: str
    innovacion: int = Field(..., ge=1, le=5)
    calidad_tecnica: int = Field(..., ge=1, le=5)
    impacto: int = Field(..., ge=1, le=5)
    comentarios: Optional[str] = None

class Evaluacion(BaseModel):
    id: int
    entrega_id: int
    juez_nombre: str
    innovacion: int
    calidad_tecnica: int
    impacto: int
    puntaje_promedio: float
    comentarios: Optional[str]

# ==========================================
# 2. BASE DE DATOS EN MEMORIA (SIMULADA)
# ==========================================

db = {
    "equipos": [],
    "mentores": [
        {"id": 1, "nombre": "Ada Lovelace", "especialidad": "Backend & Arquitectura"},
        {"id": 2, "nombre": "Alan Turing", "especialidad": "Algoritmos & IA"}
    ],
    "desafios": [
        {"id": 1, "titulo": "Eco-Tracker", "descripcion": "Aplicación para medir la huella de carbono diaria."},
        {"id": 2, "titulo": "Edu-Access", "descripcion": "Plataforma de tutorías accesibles para zonas rurales."}
    ],
    "entregas": [],
    "evaluaciones": []
}

# Contadores para simular IDs autoincrementables
counters = {
    "equipos": 1,
    "desafios": 3,
    "entregas": 1,
    "evaluaciones": 1
}

# ==========================================
# 3. RUTAS / ENDPOINTS
# ==========================================

# --- RUTA DE BIENVENIDA ---
@app.get("/", tags=["General"])
def read_root():
    return {"message": "Bienvenido al Sistema de Gestión de la Hackathon"}


# --- MÓDULO: EQUIPOS ---
@app.post("/equipos/", response_model=Equipo, status_code=status.HTTP_201_CREATED, tags=["Equipos"])
def crear_equipo(equipo_in: EquipoCreate):
    # Validar que el nombre del equipo no esté duplicado
    for eq in db["equipos"]:
        if eq["nombre"].lower() == equipo_in.nombre.lower():
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail=f"Ya existe un equipo con el nombre '{equipo_in.nombre}'"
            )
            
    nuevo_equipo = {
        "id": counters["equipos"],
        "nombre": equipo_in.nombre,
        "integrantes": equipo_in.integrantes,
        "mentor_id": None,
        "desafio_id": None
    }
    db["equipos"].append(nuevo_equipo)
    counters["equipos"] += 1
    return nuevo_equipo

@app.get("/equipos/", response_model=List[Equipo], tags=["Equipos"])
def listar_equipos():
    return db["equipos"]

@app.put("/equipos/{equipo_id}/asignar-mentor/{mentor_id}", response_model=Equipo, tags=["Equipos"])
def asignar_mentor(equipo_id: int, mentor_id: int):
    # Buscar equipo
    equipo = next((eq for eq in db["equipos"] if eq["id"] == equipo_id), None)
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
        
    # Buscar mentor
    mentor_existe = any(m["id"] == mentor_id for m in db["mentores"])
    if not mentor_existe:
        raise HTTPException(status_code=404, detail="Mentor no encontrado")
        
    equipo["mentor_id"] = mentor_id
    return equipo


# --- MÓDULO: DESAFÍOS ---
@app.get("/desafios/", response_model=List[Desafio], tags=["Desafíos"])
def listar_desafios():
    return db["desafios"]

@app.post("/desafios/", response_model=Desafio, status_code=status.HTTP_201_CREATED, tags=["Desafíos"])
def crear_desafio(desafio_in: DesafioCreate):
    nuevo_desafio = {
        "id": counters["desafios"],
        "titulo": desafio_in.titulo,
        "descripcion": desafio_in.descripcion
    }
    db["desafios"].append(nuevo_desafio)
    counters["desafios"] += 1
    return nuevo_desafio


# --- MÓDULO: ENTREGAS ---
@app.post("/entregas/", response_model=Entrega, status_code=status.HTTP_201_CREATED, tags=["Entregas"])
def realizar_entrega(entrega_in: EntregaCreate):
    # Validar existencia del equipo
    equipo = next((eq for eq in db["equipos"] if eq["id"] == entrega_in.equipo_id), None)
    if not equipo:
        raise HTTPException(status_code=404, detail="Equipo no encontrado")
        
    # Validar existencia del desafío
    desafio_existe = any(d["id"] == entrega_in.desafio_id for d in db["desafios"])
    if not desafio_existe:
        raise HTTPException(status_code=404, detail="Desafío no encontrado")
        
    # Validar que el equipo no haya entregado ya para este desafío
    ya_entregado = any(ent["equipo_id"] == entrega_in.equipo_id and ent["desafio_id"] == entrega_in.desafio_id for ent in db["entregas"])
    if ya_entregado:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Este equipo ya ha realizado una entrega para este desafío."
        )

    nueva_entrega = {
        "id": counters["entregas"],
        "equipo_id": entrega_in.equipo_id,
        "desafio_id": entrega_in.desafio_id,
        "repo_url": entrega_in.repo_url,
        "descripcion": entrega_in.descripcion,
        "fecha_entrega": datetime.now()
    }
    db["entregas"].append(nueva_entrega)
    counters["entregas"] += 1
    return nueva_entrega


# --- MÓDULO: EVALUACIONES ---
@app.post("/evaluaciones/", response_model=Evaluacion, status_code=status.HTTP_201_CREATED, tags=["Evaluaciones"])
def evaluar_entrega(evaluacion_in: EvaluacionCreate):
    # Validar existencia de la entrega
    entrega_existe = any(ent["id"] == evaluacion_in.entrega_id for ent in db["entregas"])
    if not entrega_existe:
        raise HTTPException(status_code=404, detail="Entrega no encontrada")
        
    # Calcular puntaje promedio
    promedio = round((evaluacion_in.innovacion + evaluacion_in.calidad_tecnica + evaluacion_in.impacto) / 3.0, 2)
    
    nueva_evaluacion = {
        "id": counters["evaluaciones"],
        "entrega_id": evaluacion_in.entrega_id,
        "juez_nombre": evaluacion_in.juez_nombre,
        "innovacion": evaluacion_in.innovacion,
        "calidad_tecnica": evaluacion_in.calidad_tecnica,
        "impacto": evaluacion_in.impacto,
        "puntaje_promedio": promedio,
        "comentarios": evaluacion_in.comentarios
    }
    db["evaluaciones"].append(nueva_evaluacion)
    counters["evaluaciones"] += 1
    return nueva_evaluacion