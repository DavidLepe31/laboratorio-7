import pytest
from miniapp.validacion import validar_items, validar_parametros, validar_orden

def test_validar_items_ok(items_basicos):
    assert validar_items(items_basicos) is True

@pytest.mark.parametrize("items,err", [
    ([], "ITEMS_VACIOS"),
    ([{"precio": -1, "cantidad": 1}], "PRECIO_NEGATIVO@0"),
    ([{"precio": 10, "cantidad": 0}], "CANTIDAD_INVALIDA@0"),
    ([{"precio": 10}], "FORMATO_ITEM_INVALIDO@0"),
])
def test_validar_items_errores(items, err):
    with pytest.raises(ValueError) as e:
        validar_items(items)
    assert err in str(e.value)

@pytest.mark.parametrize("desc,iva", [
    (0.0, 0.0),
    (0.5, 1.0),
    (0.1, 0.12),
])
def test_validar_parametros_ok(desc, iva):
    assert validar_parametros(desc, iva) is True

@pytest.mark.parametrize("desc,iva,err", [
    (-0.1, 0.12, "DESCUENTO_INVALIDO"),
    (0.6, 0.12, "DESCUENTO_INVALIDO"),
    (0.1, -0.01, "IVA_INVALIDO"),
    (0.1, 1.5, "IVA_INVALIDO"),
])
def test_validar_parametros_errores(desc, iva, err):
    with pytest.raises(ValueError) as e:
        validar_parametros(desc, iva)
    assert err in str(e.value)

def test_validar_orden_ok(items_basicos):
    assert validar_orden(items_basicos, 0.1, 0.12) is True
