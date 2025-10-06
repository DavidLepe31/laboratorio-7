from miniapp.accion import registrar_orden

def test_registrar_orden_incrementa_id(repo_mem):
    orden1 = {"ok": True}
    orden2 = {"ok": True}
    id1 = registrar_orden(orden1, repo_mem)
    id2 = registrar_orden(orden2, repo_mem)
    assert id1 == 1
    assert id2 == 2
