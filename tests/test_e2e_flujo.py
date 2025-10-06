from miniapp.flujo import procesar_orden

def test_procesar_orden_e2e(items_basicos, repo_mem):
    res = procesar_orden(items_basicos, descuento=0.10, iva=0.12, repo=repo_mem)
    
    assert res["orden_id"] == 1
    assert res["subtotal"] == 250.00
    assert res["descuento"] == 25.00
    assert res["iva"] == 27.00
    assert res["total"] == 252.00
