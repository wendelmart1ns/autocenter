from fastapi import APIRouter, Depends, Request
from fastapi.responses import HTMLResponse

from app.database import ANON_LIKE, fetch_one
from app.security import usuario_atual
from app.templating import templates

router = APIRouter()


@router.get("/dashboard", response_class=HTMLResponse)
def dashboard(request: Request, user=Depends(usuario_atual)):
    totais = fetch_one(
        "SELECT (SELECT COUNT(*) FROM clientes WHERE email NOT LIKE %s) AS clientes, "
        "(SELECT COUNT(*) FROM veiculos v INNER JOIN clientes c ON c.id = v.cliente_id "
        "  WHERE c.email NOT LIKE %s) AS veiculos, "
        "(SELECT COUNT(*) FROM agendamentos) AS agendamentos", (ANON_LIKE, ANON_LIKE))
    return templates.TemplateResponse(
        request, "dashboard.html", {"user": user, "active": "dashboard", "totais": totais})
