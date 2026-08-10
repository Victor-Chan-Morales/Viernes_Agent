import unittest
import os
from dotenv import load_dotenv
from google import genai

from agente import MODELO


class TestModeloGemini(unittest.TestCase):
    def test_modelo_es_valido(self):
        load_dotenv()
        api_key = os.environ.get("GEMINI_API_KEY")
        self.assertTrue(api_key, "No se encontró GEMINI_API_KEY")

        client = genai.Client(api_key=api_key)
        chat = client.chats.create(model=MODELO, config={})
        self.assertIsNotNone(chat)


if __name__ == "__main__":
    unittest.main()
