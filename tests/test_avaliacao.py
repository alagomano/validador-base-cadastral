
import pandas as pd
import pytest

from src.avaliacao import avaliar_resultado

def criar_resultado():
    return pd.DataFrame([
        {
            "id": "1",
            "status": "Válido",
            "categoria_principal": "Valido",
            "detalhes_erros": "",
        },
        {
            "id": "2",
            "status": "Inválido",
            "categoria_principal": "E-mail inválido",
            "detalhes_erros": "E-mail inválido",
        },
    ])

def criar_gabarito():
    return pd.DataFrame([
        {
            "id": "1",
            "status": "Válido",
            "categoria_principal": "Valido",
            "detalhes_erros": "Nenhum",
        },
        {
            "id": "2",
            "status": "Inválido",
            "categoria_principal": "E-mail inválido",
            "detalhes_erros": "E-mail inválido",
        },
    ])

def test_avaliar_resultado_sem_divergencias():
    metricas, divergencias = avaliar_resultado(
        criar_resultado(),
        criar_gabarito(),
    )

    assert metricas["total_registros"] == 2
    assert metricas["acuracia_classificacao"] == 100
    assert divergencias.empty

def test_avaliar_resultado_identifica_divergencia():
    resultado = criar_resultado()
    gabarito = criar_gabarito()

    resultado.loc[1, "categoria_principal"] = "CPF inválido"

    metricas, divergencias = avaliar_resultado(resultado, gabarito)

    assert metricas["acuracia_classificacao"] == 50
    assert len(divergencias) == 1
    assert divergencias.iloc[0]["id"] == "2"

def test_avaliar_resultado_identifica_ids_diferentes():
    resultado = criar_resultado()
    gabarito = criar_gabarito()

    gabarito.loc[1, "id"] = "3"

    with pytest.raises(ValueError, match="IDs diferentes"):
        avaliar_resultado(resultado, gabarito)

def test_avaliar_resultado_rejeita_ids_duplicados():
    resultado = criar_resultado()
    resultado.loc[1, "id"] = "1"

    with pytest.raises(ValueError, match="IDs duplicados"):
        avaliar_resultado(resultado, criar_gabarito())
