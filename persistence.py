import json
import os
from typing import List, Dict, Any
from models import TaskExtraction

class DynamoDBMock:
    def __init__(self, db_path: str = "database_mock.json"):
        self.db_path = db_path
        self._init_db()

    def _init_db(self):
        if not os.path.exists(self.db_path):
            with open(self.db_path, 'w', encoding='utf-8') as f:
                json.dump([], f)

    def _read_all(self) -> List[Dict[str, Any]]:
        with open(self.db_path, 'r', encoding='utf-8') as f:
            return json.load(f)

    def _write_all(self, data: List[Dict[str, Any]]):
        with open(self.db_path, 'w', encoding='utf-8') as f:
            json.dump(data, f, indent=4, ensure_ascii=False)

    def put_item(self, meeting_id: str, task_id: str, task_data: TaskExtraction):
        """Simula la inserción de un ítem en DynamoDB usando PK y SK."""
        db = self._read_all()
        
        # Estructura clásica de un ítem en DynamoDB
        item = {
            "PK": f"MEETING#{meeting_id}",
            "SK": f"TASK#{task_id}",
            "tarea": task_data.tarea,
            "responsable": task_data.responsable,
            "prioridad": task_data.prioridad
        }
        
        # Evitamos duplicados (Upsert basado en PK y SK)
        db = [i for i in db if not (i["PK"] == item["PK"] and i["SK"] == item["SK"])]
        db.append(item)
        
        self._write_all(db)

    def query_by_meeting(self, meeting_id: str) -> List[Dict[str, Any]]:
        """Simula una Query de DynamoDB filtrando por Partition Key (PK)."""
        db = self._read_all()
        target_pk = f"MEETING#{meeting_id}"
        return [item for item in db if item["PK"] == target_pk]