from pydantic import BaseModel, Field
from typing import Literal, List, Dict

class TaskExtraction(BaseModel):
    tarea: str = Field(description="Descripción clara de la tarea o compromiso identificado.")
    responsable: str = Field(description="Nombre de la persona asignada a la tarea.")
    prioridad: Literal["Alta", "Media", "Baja"] = Field(description="Prioridad de la tarea basada en el contexto o deadlines.")

class MeetingAnalysisResult(BaseModel):
    tasks: List[TaskExtraction] = Field(description="Lista de todas las tareas detectadas en la transcripción.")