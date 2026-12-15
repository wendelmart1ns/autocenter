from fastapi import APIRouter, Depends, HTTPException, Request
from fastapi.responses import HTMLResponse
from psycopg2 import errors

from app.database import ANON_LIKE, execute, fetch_all, fetch_one
from app.schemas import VeiculoIn
from app.security import usuario_atual
from app.templating import templates

router = APIRouter()


@router.get("/veiculos", response_class=HTMLResponse)
def pagina(request: Request, user=Depends(usuario_atual)):
    veiculos = fetch_all(
        "SELECT v.id, v.cliente_id, v.placa, v.marca, v.modelo, v.ano, c.nome AS proprietario "
        "FROM veiculos v INNER JOIN clientes c ON c.id = v.cliente_id "
        "WHERE c.email NOT LIKE %s ORDER BY v.placa", (ANON_LIKE,))
    clientes = fetch_all("SELECT id, nome FROM clientes WHERE email NOT LIKE %s ORDER BY nome", (ANON_LIKE,))
    return templates.TemplateResponse(
        request, "veiculos.html",
        {"user": user, "active": "veiculos", "veiculos": veiculos, "clientes": clientes})


@router.post("/api/veiculos", status_code=201)
def criar(d: VeiculoIn, user=Depends(usuario_atual)):
    # vínculo obrigatório validado também no backend
    if not fetch_one("SELECT 1 FROM clientes WHERE id = %s", (d.cliente_id,)):
        raise HTTPException(400, "Cliente inexistente: o veículo deve ser vinculado a um cliente cadastrado.")
    try:
        row = execute(
            "INSERT INTO veiculos (cliente_id, placa, marca, modelo, ano) "
            "VALUES (%s, %s, %s, %s, %s) RETURNING id",
            (d.cliente_id, d.placa, d.marca.strip(), d.modelo.strip(), d.ano))
    except errors.UniqueViolation:
        raise HTTPException(409, "Já existe um veículo com esta placa.")
    return {"id": row["id"]}


@router.put("/api/veiculos/{veiculo_id}")
def atualizar(veiculo_id: int, d: VeiculoIn, user=Depends(usuario_atual)):
    atual = fetch_one("SELECT cliente_id FROM veiculos WHERE id = %s", (veiculo_id,))
    if not atual:
        raise HTTPException(404, "Veículo não encontrado.")
    if not fetch_one("SELECT 1 FROM clientes WHERE id = %s", (d.cliente_id,)):
        raise HTTPException(400, "Cliente inexistente: o veículo deve ser vinculado a um cliente cadastrado.")
    if d.cliente_id != atual["cliente_id"] and fetch_one(
            "SELECT 1 FROM agendamentos WHERE veiculo_id = %s", (veiculo_id,)):
        raise HTTPException(409, "Este veículo possui agendamentos: não é possível trocar o proprietário.")
    try:
        execute("UPDATE veiculos SET cliente_id = %s, placa = %s, marca = %s, modelo = %s, ano = %s WHERE id = %s",
                (d.cliente_id, d.placa, d.marca.strip(), d.modelo.strip(), d.ano, veiculo_id))
    except errors.UniqueViolation:
        raise HTTPException(409, "Já existe um veículo com esta placa.")
    return {"id": veiculo_id}


@router.delete("/api/veiculos/{veiculo_id}")
def excluir(veiculo_id: int, user=Depends(usuario_atual)):
    row = execute(
        "DELETE FROM veiculos WHERE id = %s "
        "AND NOT EXISTS (SELECT 1 FROM agendamentos WHERE veiculo_id = %s) RETURNING id",
        (veiculo_id, veiculo_id))
    if not row:
        if not fetch_one("SELECT 1 FROM veiculos WHERE id = %s", (veiculo_id,)):
            raise HTTPException(404, "Veículo não encontrado.")
        raise HTTPException(409, "Este veículo possui agendamentos. Exclua os agendamentos antes de excluir o veículo.")
    return {"id": row["id"]}
