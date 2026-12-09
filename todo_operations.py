from os.path import join
from pathlib import Path

TODOS_FILE = Path("textos/todos.txt")


def add_todo(texto):
    """Read a text file and add a new todo at the end of the file"""

    with TODOS_FILE.open("a") as file:
        file.write(f"{texto}\n")


def save_todos(contenido):
    """Abre un archivo de texto y guarda el contenido"""
    with TODOS_FILE.open("w") as file:
        file.write("\n".join(contenido) + "\n")


def read_todos():
    """Read a todos list and returns it with a number"""
    with TODOS_FILE.open("r") as file:
        return [line.strip() for line in file.readlines()]
