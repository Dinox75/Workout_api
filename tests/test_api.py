import os
import tempfile
import unittest
from pathlib import Path
from unittest.mock import patch

from fastapi.testclient import TestClient


class WorkoutApiTest(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.scratch = tempfile.TemporaryDirectory()
        cls.addClassCleanup(cls.scratch.cleanup)
        cls.database = Path(cls.scratch.name) / "test.db"
        with patch.dict(os.environ, {"WORKOUT_DB_PATH": str(cls.database)}):
            from database import engine
            from main import app
        cls.engine = engine
        cls.addClassCleanup(engine.dispose)
        cls.client = TestClient(app)
        cls.addClassCleanup(cls.client.close)

    def test_crud_without_returning_document(self):
        self.assertEqual(self.client.get("/").status_code, 200)
        self.assertTrue(self.database.is_file())
        athlete = {
            "nome": "Atleta Ficticia", "cpf": "fixture-do-not-use",
            "centro_treinamento": "Centro Exemplo", "categoria": "Teste",
        }
        created = self.client.post("/atletas/", json=athlete)
        self.assertEqual(created.status_code, 200, created.text)
        self.assertNotIn("cpf", created.json())
        athlete_id = created.json()["id"]
        duplicate = self.client.post("/atletas/", json=athlete)
        self.assertEqual(duplicate.status_code, 409)
        self.assertNotIn(athlete["cpf"], duplicate.text)
        listed = self.client.get("/atletas/").json()["items"]
        self.assertTrue(any(row["id"] == athlete_id for row in listed))
        self.assertTrue(all("cpf" not in row for row in listed))
        updated = self.client.put(f"/atletas/{athlete_id}", json={**athlete, "nome": "Outro Nome Exemplo"})
        self.assertEqual(updated.status_code, 200)
        self.assertNotIn("cpf", updated.json())
        self.assertEqual(self.client.delete(f"/atletas/{athlete_id}").status_code, 200)
