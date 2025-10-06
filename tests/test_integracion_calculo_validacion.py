import pytest
from miniapp.validacion import validar_orden
from miniapp.calculo import calcular_total

def test_validacion_mas_calculo_ok(items_basicos):
    
    validar_orden(items_basicos, 0.10, 0.12)
    tot = calcular_total(items_basicos, 0.10, 0.12)
    assert tot["subtotal"] == 250.00
    assert tot["descuento"] == 25.00
    assert tot["iva"] == 27.00
    assert tot["total"] == 252.00

def test_validacion_cae_con_descuento_invalido(items_basicos):
    with pytest.raises(ValueError):
        validar_orden(items_basicos, 0.9, 0.12)  # desc inválido
