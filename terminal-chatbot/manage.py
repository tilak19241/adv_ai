"""Start the Django terminal chatbot with python manage.py chat."""
import sys

from django.conf import settings
from django.core.management import execute_from_command_line

if __name__ == "__main__":
    # A terminal-only project needs no web server, URL routes, or admin site.
    settings.configure(INSTALLED_APPS=["assistant_app"], USE_TZ=True)
    execute_from_command_line(sys.argv)
