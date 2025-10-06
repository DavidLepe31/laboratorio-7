from typing import List, Dict

Item = Dict[str, float]

def validar_items(items: List[Item]) -> bool:
    if not items:
        raise ValueError("ITEMS_VACIOS")

    for i, it in enumerate(items):
        if "precio" not in it or "cantidad" not in it:
            raise ValueError(f"FORMATO_ITEM_INVALIDO@{i}")
        if it["precio"] < 0:
            raise ValueError(f"PRECIO_NEGATIVO@{i}")
        if it["cantidad"] <= 0:
            raise ValueError(f"CANTIDAD_INVALIDA@{i}")
    return True

def validar_parametros(descuento: float, iva: float) -> bool:
    if not (0.0 <= descuento <= 0.5):
        raise ValueError("DESCUENTO_INVALIDO")
    if not (0.0 <= iva <= 1.0):
        raise ValueError("IVA_INVALIDO")
    return True

def validar_orden(items: List[Item], descuento: float, iva: float) -> bool:
    validar_items(items)
    validar_parametros(descuento, iva)
    return True
