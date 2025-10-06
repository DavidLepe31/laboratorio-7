from typing import List, Dict

Item = Dict[str, float]

def calcular_total(items: List[Item], descuento: float = 0.0, iva: float = 0.12) -> Dict[str, float]:
    """
    Calcula subtotal, descuento aplicado, IVA y total.
    - items: [{'precio': float, 'cantidad': float}, ...]
    - descuento: proporción 0.0..0.5
    - iva: proporción 0.0..1.0
    """
    subtotal = sum(item["precio"] * item["cantidad"] for item in items)
    subtotal = round(subtotal, 2)

    descuento_monto = round(subtotal * descuento, 2)
    base = subtotal - descuento_monto

    iva_monto = round(base * iva, 2)
    total = round(base + iva_monto, 2)

    return {
        "subtotal": subtotal,
        "descuento": descuento_monto,
        "iva": iva_monto,
        "total": total,
    }
