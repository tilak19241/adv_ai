# Django terminal chatbot

Open this folder in VS Code. Use Python 3.12. In the Command Palette select
Python: Create Environment, choose Venv, select Python 3.12, and choose
requirements.txt if prompted. Open a new integrated terminal and run:

    python -m pip install -r requirements.txt
    python manage.py chat

Try "Good morning! How are you doing?" followed by "You're welcome."
Type /quit to finish. The Django command lives in
assistant_app/management/commands/chat.py. Edit CONVERSATIONS to teach it
new exchanges. Each launch trains a fresh in-memory SQLite database.

To submit, capture the VS Code terminal after the two exchanges. Use Source
Control > Publish to GitHub, sign in and choose a repository visibility that
allows your instructor access. Copy the repository URL into the Word document.
