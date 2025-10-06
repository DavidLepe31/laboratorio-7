from typing import List, Dict, Any
from .validacion import validar_orden
from .calculo import calcular_total
from .accion import registrar_orden, InMemoryRepo

Item = Dict[str, float]

def procesar_orden(
    items: List[Item],
    descuento: float,
    iva: float,
    repo: InMemoryRepo,
) -> Dict[str, Any]:
    """
    Flujo completo:
      1) validación
      2) cálculo de totales
      3) acción (persistir la orden)
    """
    validar_orden(items, descuento, iva)
    totales = calcular_total(items, descuento, iva)

    orden = {
        "items": items,
        "descuento": descuento,
        "iva": iva,
        "totales": totales,
    }
    orden_id = registrar_orden(orden, repo)

    return {"orden_id": orden_id, **totales}
