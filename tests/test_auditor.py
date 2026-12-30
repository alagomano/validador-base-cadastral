
import pandas as pd

from src.auditor import auditar_base

def criar_base_teste():
    return pd.DataFrame([
        {
            "id": "1",
            "nome": "Nicolas Brayan",
            "cpf": "529.982.247-25",
            "email": "nicolas@email.com",
            "telefone": "21999999999",
            "data_nascimento": "15/08/2000",
            "data_cadastro": "01/01/2026",
        },
        {
            "id": "2",
            "nome": "",
            "cpf": "111.111.111-11",
            "email": "email_invalido",
            "telefone": "21988888888",
            "data_nascimento": "32/01/2000",
            "data_cadastro": "01/01/2026",
        },
    ])

def test_auditar_base_classifica_registro_valido():
    df = criar_base_teste()

    resultado = auditar_base(df)

    assert resultado.loc[0, "status"] == "Válido"
    assert resultado.loc[0, "quantidade_erros"] == 0

def test_auditar_base_identifica_multiplos_erros():
    df = criar_base_teste()

    resultado = auditar_base(df)

    assert resultado.loc[1, "status"] == "Inválido"
    assert resultado.loc[1, "categoria_principal"] == "Múltiplos erros"
    assert resultado.loc[1, "quantidade_erros"] == 4

def test_auditar_base_identifica_cpf_duplicado():
    df = criar_base_teste()

    df.loc[1, "cpf"] = "52998224725"

    resultado = auditar_base(df)

    assert resultado.loc[0, "detalhes_erros"] == "CPF duplicado"
    assert "CPF duplicado" in resultado.loc[1, "detalhes_erros"]

def test_auditar_base_preserva_dataframe_original():
    df = criar_base_teste()
    copia_original = df.copy(deep=True)

    auditar_base(df)

    pd.testing.assert_frame_equal(df, copia_original)

def test_auditar_base_retorna_colunas_de_auditoria():
    df = criar_base_teste()

    resultado = auditar_base(df)

    colunas_esperadas = [
        "status",
        "quantidade_erros",
        "detalhes_erros",
        "categoria_principal",
    ]

    for coluna in colunas_esperadas:
        assert coluna in resultado.columns
