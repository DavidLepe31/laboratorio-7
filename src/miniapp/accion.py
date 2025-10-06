from typing import Dict, Any

class InMemoryRepo:
    """
    Repositorio en memoria para simular 'guardar' la orden.
    """
    def __init__(self) -> None:
        self._data: Dict[int, Any] = {}
        self._seq = 0

    def save(self, orden: Dict[str, Any]) -> int:
        self._seq += 1
        self._data[self._seq] = orden
        return self._seq

def registrar_orden(orden: Dict[str, Any], repo: InMemoryRepo) -> int:
    """
    Registra la orden y retorna el ID asignado por el repositorio.
    """
    return repo.save(orden)
