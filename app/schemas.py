"""Schemas Pydantic: validação de entrada."""
import re
from datetime import datetime
from zoneinfo import ZoneInfo

from pydantic import BaseModel, Field, field_validator

from app.security import cpf_valido, somente_digitos

EMAIL_RE = r"^[^@\s]+@[^@\s]+\.[^@\s]+$"

DDDS_VALIDOS = {11, 12, 13, 14, 15, 16, 17, 18, 19, 21, 22, 24, 27, 28, 31, 32, 33, 34, 35, 37, 38,
                41, 42, 43, 44, 45, 46, 47, 48, 49, 51, 53, 54, 55, 61, 62, 63, 64, 65, 66, 67, 68, 69,
                71, 73, 74, 75, 77, 79, 81, 82, 83, 84, 85, 86, 87, 88, 89, 91, 92, 93, 94, 95, 96, 97, 98, 99}


FUSO = ZoneInfo("America/Sao_Paulo")


def nao_passado(v: datetime) -> datetime:
    """Recusa data e hora que já passaram (horário de Brasília, pois o servidor roda em UTC)."""
    if v.tzinfo is not None:
        v = v.astimezone(FUSO).replace(tzinfo=None)
    agora = datetime.now(FUSO).replace(tzinfo=None, second=0, microsecond=0)
    if v < agora:
        raise ValueError("Não é possível agendar para uma data e horário que já passaram.")
    return v


def formatar_telefone(valor: str) -> str:
    """Valida telefone brasileiro (celular ou fixo) e devolve no padrão (11) 98765-4321."""
    if not re.fullmatch(r"[0-9\s()+.\-]+", valor):
        raise ValueError("Telefone inválido: use apenas números, ex.: (11) 98765-4321.")
    d = re.sub(r"\D", "", valor)
    if len(d) in (12, 13) and d.startswith("55"):  # aceita o código do país
        d = d[2:]
    if len(d) not in (10, 11):
        raise ValueError("Telefone inválido: informe DDD + número, ex.: (11) 98765-4321.")
    if int(d[:2]) not in DDDS_VALIDOS:
        raise ValueError("DDD inválido.")
    if len(set(d[2:])) == 1:
        raise ValueError("Telefone inválido.")
    if len(d) == 11 and d[2] != "9":
        raise ValueError("Celular deve começar com 9 depois do DDD.")
    if len(d) == 10 and d[2] not in "2345":
        raise ValueError("Telefone fixo deve começar com 2, 3, 4 ou 5 depois do DDD.")
    return f"({d[:2]}) {d[2:7]}-{d[7:]}" if len(d) == 11 else f"({d[:2]}) {d[2:6]}-{d[6:]}"


class ClienteIn(BaseModel):
    nome: str = Field(min_length=3, max_length=120)
    cpf: str
    telefone: str = Field(max_length=25)
    email: str = Field(max_length=150, pattern=EMAIL_RE)

    @field_validator("cpf")
    @classmethod
    def _cpf(cls, v):
        d = somente_digitos(v)
        if not cpf_valido(d):
            raise ValueError("CPF inválido.")
        return d

    @field_validator("telefone")
    @classmethod
    def _telefone(cls, v):
        return formatar_telefone(v.strip())


class VeiculoIn(BaseModel):
    cliente_id: int
    placa: str
    marca: str = Field(min_length=2, max_length=60)
    modelo: str = Field(min_length=1, max_length=80)
    ano: int = Field(ge=1950, le=2100)

    @field_validator("placa")
    @classmethod
    def _placa(cls, v):
        p = v.strip().upper().replace("-", "").replace(" ", "")
        antiga = re.fullmatch(r"[A-Z]{3}[0-9]{4}", p)              # ABC-1234
        mercosul = re.fullmatch(r"[A-Z]{3}[0-9][A-Z][0-9]{2}", p)  # ABC1D23
        if not (antiga or mercosul):
            raise ValueError("Placa inválida. Use ABC-1234 (padrão antigo) ou ABC1D23 (Mercosul).")
        return p


class AgendamentoIn(BaseModel):
    cliente_id: int
    veiculo_id: int
    data_hora: datetime
    servico: str = Field(min_length=3, max_length=150)

    @field_validator("data_hora")
    @classmethod
    def _futuro(cls, v):
        return nao_passado(v)


class ReagendarIn(BaseModel):
    data_hora: datetime

    @field_validator("data_hora")
    @classmethod
    def _futuro(cls, v):
        return nao_passado(v)
