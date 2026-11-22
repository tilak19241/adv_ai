"""Run an interactive session with a locally trained ChatterBot."""
from chatterbot import ChatBot
from chatterbot.tagging import LowercaseTagger
from chatterbot.trainers import ListTrainer
from django.core.management.base import BaseCommand


CONVERSATIONS = [
    ["Good morning! How are you doing?",
     "I am doing very well, thank you for asking.",
     "You're welcome.", "Do you like hats?"],
    ["Hello!", "Hi! How can I help you today?"],
    ["What can you do?", "I can chat about greetings and hobbies."],
    ["What is your favorite hobby?", "I like learning new words."],
]


class Command(BaseCommand):
    help = "Train a small chatbot and chat in the terminal."

    def handle(self, *args, **options):
        # Start with the same training set each time. No chat history is saved.
        bot = ChatBot(
            "StudyBot", database_uri="sqlite:///:memory:",
            tagger=LowercaseTagger, read_only=True,
        )
        trainer = ListTrainer(bot)
        for conversation in CONVERSATIONS:
            trainer.train(conversation)

        self.stdout.write("StudyBot is ready. Type /quit to leave.")
        try:
            while True:
                message = input("user: ").strip()
                if message.casefold() == "/quit":
                    break
                if message:
                    self.stdout.write(f"bot: {bot.get_response(message)}")
        except (EOFError, KeyboardInterrupt):
            self.stdout.write("")
        self.stdout.write("bot: Goodbye!")
