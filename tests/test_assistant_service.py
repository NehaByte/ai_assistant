import unittest

from src.local_ai_assistant.services.assistant_service import AssistantService


class DummyClient:
    def ask(self, question: str) -> str:
        return f"reply: {question}"


class AssistantServiceTests(unittest.TestCase):
    def test_assistant_service_rejects_blank_questions(self) -> None:
        service = AssistantService(client=DummyClient())

        with self.assertRaisesRegex(ValueError, "cannot be empty"):
            service.ask("   ")

    def test_assistant_service_returns_client_response(self) -> None:
        service = AssistantService(client=DummyClient())

        self.assertEqual(service.ask("Check disk space"), "reply: Check disk space")


if __name__ == "__main__":
    unittest.main()
