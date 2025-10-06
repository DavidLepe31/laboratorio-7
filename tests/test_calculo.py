import pytest
from miniapp.calculo import calcular_total

@pytest.mark.parametrize(
    "items,descuento,iva,esperado",
    [
        # Sin descuento, IVA 12%
        ([{"precio": 100, "cantidad": 2}, {"precio": 50, "cantidad": 1}], 0.0, 0.12,
         {"subtotal": 250.00, "descuento": 0.00, "iva": 30.00, "total": 280.00}),
        # Con 10% descuento, IVA 12%
        ([{"precio": 100, "cantidad": 2}, {"precio": 50, "cantidad": 1}], 0.10, 0.12,
         {"subtotal": 250.00, "descuento": 25.00, "iva": 27.00, "total": 252.00}),
        # Bordes: sin IVA, con descuento
        ([{"precio": 80, "cantidad": 1}], 0.25, 0.0,
         {"subtotal": 80.00, "descuento": 20.00, "iva": 0.00, "total": 60.00}),
    ],
)
def test_calcular_total_parametrizado(items, descuento, iva, esperado):
    res = calcular_total(items, descuento, iva)
    assert res == esperado

def test_redondeo_centesimos():
    res = calcular_total([{"precio": 33.335, "cantidad": 3}])  # 100.005 -> 100.00 subtotal
    assert res["subtotal"] == 100.00
