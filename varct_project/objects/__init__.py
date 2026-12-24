from .engine import Engine  # Импортирует класс Engine из соседнего файла engine.py внутри того же пакета[cite: 141]
from .stage import Stage  # Импортирует класс Stage из соседнего файла stage.py[cite: 141]
from .parachute import Parachute  # Импортирует класс Parachute из соседнего файла parachute.py[cite: 141]

__all__ = ["Engine", "Stage", "Parachute"]  # Определяет список имён, которые экспортируются при `from package import *`[cite: 141]