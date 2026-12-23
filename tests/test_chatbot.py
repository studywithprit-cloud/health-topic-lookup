import unittest
from app import app
from src.chatbot import ChatBot

class TestMedicalChatbot(unittest.TestCase):
    def setUp(self):
        self.chatbot = ChatBot()

    def test_known_question(self):
        answer = self.chatbot.get_response("Compare the common cold and influenza")
        self.assertIn("https://medlineplus.gov/commoncold.html", answer)
        self.assertIn("https://medlineplus.gov/flu.html", answer)

    def test_unknown_question(self):
        answer = self.chatbot.get_response("Is this fluorescent?")
        self.assertTrue(answer.startswith("No matching topic."))

    def test_http_chat(self):
        with app.test_client() as client:
            self.assertEqual(client.get("/").status_code, 200)
            result = client.post("/get_response", json={"message": "Headache"})
            self.assertEqual(result.status_code, 200)
            self.assertIn("https://medlineplus.gov/headache.html", result.json["response"])
            for payload in ({}, {"message": []}, {"message": " "}, {"message": "x" * 101}):
                self.assertEqual(client.post("/get_response", json=payload).status_code, 400)

if __name__ == '__main__':
    unittest.main()
