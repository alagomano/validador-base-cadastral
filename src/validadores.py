
import re
from datetime import datetime, date

def validar_nome(nome: str) -> str | None:
    if not nome or not nome.strip():
        return "Nome vazio"

    return None

def validar_cpf(cpf: str) -> str | None:
    if not cpf or not cpf.strip():
        return "CPF vazio"

    numeros = re.sub(r"\D", "", cpf)

    if len(numeros) != 11:
        return "CPF inválido"

    if len(set(numeros)) == 1:
        return "CPF inválido"

    # Primeiro dígito verificador
    soma = sum(int(numeros[i]) * (10 - i) for i in range(9))
    resto = (soma * 10) % 11
    primeiro_digito = 0 if resto == 10 else resto

    if primeiro_digito != int(numeros[9]):
        return "CPF inválido"

    # Segundo dígito verificador
    soma = sum(int(numeros[i]) * (11 - i) for i in range(10))
    resto = (soma * 10) % 11
    segundo_digito = 0 if resto == 10 else resto

    if segundo_digito != int(numeros[10]):
        return "CPF inválido"

    return None

def validar_email(email: str) -> str | None:
    if not email or not email.strip():
        return "E-mail vazio"

    padrao = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

    if not re.match(padrao, email.strip()):
        return "E-mail inválido"

    return None

def validar_data_nascimento(data_nascimento: str) -> str | None:
    try:
        data = datetime.strptime(data_nascimento.strip(), "%d/%m/%Y").date()
    except (ValueError, AttributeError):
        return "Data inválida"

    if data > date.today():
        return "Data futura"

    return None
