
import pytest

from src.validadores import (
    validar_nome,
    validar_cpf,
    validar_email,
    validar_data_nascimento,
)

@pytest.mark.parametrize(
    "nome, esperado",
    [
        ("Nicolas Brayan", None),
        ("", "Nome vazio"),
        ("   ", "Nome vazio"),
    ],
)
def test_validar_nome(nome, esperado):
    assert validar_nome(nome) == esperado


@pytest.mark.parametrize(
    "cpf, esperado",
    [
        ("529.982.247-25", None),
        ("52998224725", None),
        ("111.111.111-11", "CPF inválido"),
        ("12345678901", "CPF inválido"),
        ("12345", "CPF inválido"),
        ("", "CPF vazio"),
    ],
)
def test_validar_cpf(cpf, esperado):
    assert validar_cpf(cpf) == esperado

@pytest.mark.parametrize(
    "email, esperado",
    [
        ("usuario@email.com", None),
        ("nome.sobrenome@gmail.com", None),
        ("bruno@@outlook.com", "E-mail inválido"),
        ("usuario@email", "E-mail inválido"),
        ("", "E-mail vazio"),
    ],
)
def test_validar_email(email, esperado):
    assert validar_email(email) == esperado

@pytest.mark.parametrize(
    "data, esperado",
    [
        ("15/08/2000", None),
        ("32/01/1990", "Data inválida"),
        ("31/02/2000", "Data inválida"),
        ("", "Data inválida"),
        ("31/12/2999", "Data futura"),
    ],
)
def test_validar_data_nascimento(data, esperado):
    assert validar_data_nascimento(data) == esperado
