from pathlib import Path

import pandas as pd

DIRETORIO_PROJETO = Path(__file__).resolve().parent.parent
ARQUIVO_ENTRADA = DIRETORIO_PROJETO / "data" / "input" / "novos_clientes.xlsx"
NOME_ABA = "Cadastros"

COLUNAS_OBRIGATORIAS = [
    "id",
    "nome",
    "cpf",
    "email",
    "telefone",
    "data_nascimento",
    "data_cadastro",
]

def carregar_planilha(caminho: Path = ARQUIVO_ENTRADA) -> pd.DataFrame:
    if not caminho.exists():
        raise FileNotFoundError(f"Arquivo não encontrado: {caminho}")

    df = pd.read_excel(
        caminho,
        sheet_name=NOME_ABA,
        dtype=str,
        keep_default_na=False,
        engine="openpyxl",
    )

    colunas_ausentes = [
        coluna for coluna in COLUNAS_OBRIGATORIAS if coluna not in df.columns
    ]

    if colunas_ausentes:
        raise ValueError(
            "A planilha não possui todas as colunas obrigatórias. "
            f"Colunas ausentes: {colunas_ausentes}"
        )

    return df

def apresentar_diagnostico(df: pd.DataFrame) -> None:
    print("\n========== DIAGNÓSTICO DA BASE CADASTRAL ==========")
    print(f"Total de registros: {len(df)}")
    print(f"Total de colunas: {len(df.columns)}")

    print("\nColunas identificadas:")
    for coluna in df.columns:
        print(f"- {coluna}")

    print("\nCampos vazios por coluna:")
    for coluna in df.columns:
        vazios = df[coluna].str.strip().eq("").sum()
        print(f"- {coluna}: {vazios}")

    print("===================================================\n")