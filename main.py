import uuid
import json
from config import TRANSCRIPTION_TEXT
from extractor import MeetingExtractor
from persistence import DynamoDBMock

def main():
    print("** Iniciando Extractor de Compromisos de Reuniones...")
    
    # 1. Instanciar componentes
    extractor = MeetingExtractor()
    db = DynamoDBMock()
    
    # Definimos un ID único conceptual para esta reunión particular
    meeting_id = "MTG-2026-05-19" 
    
    print("\n Analizando transcripción con LLM (y aplicando Guardrails)...")
    try:
        result = extractor.extract_commitments(TRANSCRIPTION_TEXT)
        
        print(f"✅ Extracción exitosa. Se encontraron {len(result.tasks)} tareas.")
        
        # 2. Persistir cada tarea simulando DynamoDB
        for task in result.tasks:
            # Generamos un ID único para la SK de la tarea
            task_id = str(uuid.uuid4())[:8] 
            db.put_item(meeting_id=meeting_id, task_id=task_id, task_data=task)
            print(f" Guardado en DB Mock -> [PK: MEETING#{meeting_id} | SK: TASK#{task_id}] Asignado a: {task.responsable}")
            
        # 3. Validar la persistencia haciendo un Query conceptual
        print("\n Verificando datos guardados mediante Query (Filter por PK):")
        saved_items = db.query_by_meeting(meeting_id)
        print(json.dumps(saved_items, indent=2, ensure_ascii=False))
        
    except Exception as e:
        print(f" Ocurrió un error en el flujo: {e}")

if __name__ == "__main__":
    # Cargar variables de entorno antes de ejecutar
    from dotenv import load_dotenv
    load_dotenv()
    main()