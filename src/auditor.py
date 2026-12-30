
import re

import pandas as pd

from src.validadores import (
    validar_nome,
    validar_cpf,
    validar_email,
    validar_data_nascimento,
)

def normalizar_cpf(cpf: str) -> str:
    return re.sub(r"\D", "", cpf)

def auditar_base(df: pd.DataFrame) -> pd.DataFrame:

    resultado = df.copy()

    cpfs = resultado["cpf"].apply(normalizar_cpf)

    cpf_preenchido = cpfs.ne("")
    cpf_duplicado = cpf_preenchido & cpfs.duplicated(keep=False)

    status = []
    quantidades = []
    detalhes = []
    categorias = []

    for indice, registro in resultado.iterrows():
        erros = []

        # Validações individuais.
        erro_nome = validar_nome(registro["nome"])
        erro_cpf = validar_cpf(registro["cpf"])
        erro_email = validar_email(registro["email"])
        erro_data = validar_data_nascimento(
            registro["data_nascimento"]
        )

        for erro in (erro_nome, erro_cpf, erro_email, erro_data):
            if erro:
                erros.append(erro)

        if cpf_duplicado.loc[indice]:
            erros.append("CPF duplicado")

        quantidades.append(len(erros))

        if erros:
            status.append("Inválido")
            detalhes.append("; ".join(erros))

            if len(erros) > 1:
                categorias.append("Múltiplos erros")
            else:
                categorias.append(erros[0])
        else:
            status.append("Válido")
            detalhes.append("")
            categorias.append("Valido")

    resultado["status"] = status
    resultado["quantidade_erros"] = quantidades
    resultado["detalhes_erros"] = detalhes
    resultado["categoria_principal"] = categorias

    return resultado
