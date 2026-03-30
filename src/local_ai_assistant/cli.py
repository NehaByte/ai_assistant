from __future__ import annotations

from .logging_config import setup_logging
from .services.assistant_service import AssistantService


def main() -> None:
    setup_logging()
    service = AssistantService()

    print("Local AI Assistant CLI")
    print("Type 'exit' to quit.\n")

    while True:
        user_input = input("Ask your infra question: ").strip()

        if user_input.lower() == "exit":
            print("Goodbye.")
            break

        if not user_input:
            print("Please enter a valid question.\n")
            continue

        try:
            answer = service.ask(user_input)
        except Exception as exc:
            print(f"\nError: {exc}\n")
            continue

        print(f"\nAI:\n{answer}\n")


if __name__ == "__main__":
    main()
