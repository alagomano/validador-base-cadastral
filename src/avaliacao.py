import pandas as pd


def avaliar_resultado(
    resultado: pd.DataFrame,
    gabarito: pd.DataFrame,
) -> tuple[dict, pd.DataFrame]:
    colunas = [
        "id",
        "status",
        "categoria_principal",
        "detalhes_erros",
    ]

    for coluna in colunas:
        if coluna not in resultado.columns:
            raise ValueError(
                f"O resultado da auditoria não possui a coluna: {coluna}"
            )

        if coluna not in gabarito.columns:
            raise ValueError(
                f"O Gabarito não possui a coluna: {coluna}"
            )

    resultado = resultado[colunas].copy().rename(
        columns={
            "status": "status_obtido",
            "categoria_principal": "categoria_obtida",
            "detalhes_erros": "detalhes_obtidos",
        }
    )

    gabarito = gabarito[colunas].copy().rename(
        columns={
            "status": "status_esperado",
            "categoria_principal": "categoria_esperada",
            "detalhes_erros": "detalhes_esperados",
        }
    )

    resultado["id"] = resultado["id"].astype(str).str.strip()
    gabarito["id"] = gabarito["id"].astype(str).str.strip()

    if resultado["id"].duplicated().any():
        raise ValueError("Existem IDs duplicados no resultado da auditoria.")

    if gabarito["id"].duplicated().any():
        raise ValueError("Existem IDs duplicados no Gabarito.")

    comparacao = resultado.merge(
        gabarito,
        on="id",
        how="outer",
        indicator=True,
        validate="one_to_one",
    )

    if not comparacao["_merge"].eq("both").all():
        raise ValueError(
            "As bases possuem IDs diferentes. "
            "Verifique os registros ausentes em cada arquivo."
        )

    comparacao["status_correto"] = (
        comparacao["status_obtido"]
        == comparacao["status_esperado"]
    )

    comparacao["categoria_correta"] = (
        comparacao["categoria_obtida"]
        == comparacao["categoria_esperada"]
    )

    comparacao["classificacao_correta"] = (
        comparacao["status_correto"]
        & comparacao["categoria_correta"]
    )

    metricas = {
        "total_registros": len(comparacao),
        "acuracia_status": comparacao["status_correto"].mean() * 100,
        "acuracia_categoria": comparacao["categoria_correta"].mean() * 100,
        "acuracia_classificacao": (
            comparacao["classificacao_correta"].mean() * 100
        ),
        "divergencias_status": int(
            (~comparacao["status_correto"]).sum()
        ),
        "divergencias_categoria": int(
            (~comparacao["categoria_correta"]).sum()
        ),
        "classificacoes_corretas": int(
            comparacao["classificacao_correta"].sum()
        ),
    }

    divergencias = comparacao.loc[
        ~comparacao["classificacao_correta"],
        [
            "id",
            "status_obtido",
            "status_esperado",
            "categoria_obtida",
            "categoria_esperada",
        ],
    ].copy()

    return metricas, divergencias