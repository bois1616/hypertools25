from contextlib import contextmanager  # Importiert das contextmanager-Dekorator-Tool, um eigene Kontextmanager zu erstellen

@contextmanager  # Dekoriert die Funktion als Kontextmanager, sodass sie mit 'with' verwendet werden kann
def guard(condition, message="Guard failed"):
    """
    Ein Kontextmanager, der eine Bedingung prüft und bei Nichterfüllung eine Exception auslöst.
    Args:
        condition (Callable): Eine Funktion, die True oder False zurückgibt.
        message (str): Fehlermeldung, falls die Bedingung nicht erfüllt ist.
    Raises:
        ValueError: Wenn die Bedingung nicht erfüllt ist.
    """
    if not condition():  # Prüft, ob die Bedingung erfüllt ist
        raise ValueError(message)  # Wirft eine Exception, falls die Bedingung fehlschlägt
    yield  # Gibt die Kontrolle an den Kontextblock weiter

data = {"user": "Alice"}  # Beispiel-Datenstruktur mit einem Schlüssel 'user'

with guard(lambda: "user" in data):  # Benutzt den Kontextmanager, um sicherzustellen, dass 'user' im Dictionary enthalten ist
    print(data["user"])  # Gibt den Wert des Schlüssels 'user' aus, falls die Bedingung erfüllt ist
