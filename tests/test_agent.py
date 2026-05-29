from agente_ucv.agent import explicar_concepto

def test_explicar_concepto_exitoso():
    resultado = explicar_concepto("api")
    assert resultado["status"] == "success"
    assert "comunicación entre sistemas" in resultado["explicacion"]

def test_explicar_concepto_con_espacios_y_mayusculas():
    resultado = explicar_concepto("  ALGORITMO  ")
    assert resultado["status"] == "success"
    assert "secuencia de pasos" in resultado["explicacion"]

def test_explicar_concepto_no_encontrado():
    resultado = explicar_concepto("blockchain")
    assert resultado["status"] == "not_found"
    assert resultado["explicacion"] == "Concepto no registrado."