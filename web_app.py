from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates

from gmail_service import get_unread_emails
from ai_summary import summarize_email
from database import init_db, get_cached_summary, save_summary

app = FastAPI(debug=True)
templates = Jinja2Templates(directory="templates")

init_db()


def get_priority(summary):
    text = summary.lower()

    if "prioridad: alta" in text:
        return "Alta"
    if "prioridad: media" in text:
        return "Media"
    if "prioridad: baja" in text:
        return "Baja"

    return "Baja"


def get_action(summary):
    for line in summary.splitlines():
        clean_line = line.strip()

        if clean_line.lower().startswith("acción:"):
            return clean_line.split(":", 1)[1].strip()

        if clean_line.lower().startswith("accion:"):
            return clean_line.split(":", 1)[1].strip()

    return "Sin acción detectada"


@app.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html",
        context={
            "emails": [],
            "tasks": [],
            "stats": {"total": 0, "alta": 0, "media": 0, "baja": 0},
            "analizado": False,
            "error": None
        }
    )


@app.get("/analizar", response_class=HTMLResponse)
def analizar(request: Request):
    try:
        emails = get_unread_emails(max_results=5)

        resultados = []
        tasks = []
        stats = {"total": 0, "alta": 0, "media": 0, "baja": 0}

        for email in emails:
            email_id = email.get("id")
            sender = email.get("from", "Desconocido")
            subject = email.get("subject", "Sin asunto")
            body = email.get("body", "")

            cached = get_cached_summary(email_id)

            if cached:
                resumen, prioridad, accion = cached
            else:
                resumen = summarize_email(subject, body)
                prioridad = get_priority(resumen)
                accion = get_action(resumen)

                save_summary(
                    email_id=email_id,
                    sender=sender,
                    subject=subject,
                    summary=resumen,
                    priority=prioridad,
                    action=accion
                )

            stats["total"] += 1

            if prioridad == "Alta":
                stats["alta"] += 1
            elif prioridad == "Media":
                stats["media"] += 1
            else:
                stats["baja"] += 1

            if accion and accion != "Sin acción detectada":
                tasks.append(accion)

            resultados.append({
                "from": sender,
                "subject": subject,
                "summary": resumen,
                "priority": prioridad,
                "action": accion
            })

        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "emails": resultados,
                "tasks": tasks,
                "stats": stats,
                "analizado": True,
                "error": None
            }
        )

    except Exception as error:
        return templates.TemplateResponse(
            request=request,
            name="index.html",
            context={
                "emails": [],
                "tasks": [],
                "stats": {"total": 0, "alta": 0, "media": 0, "baja": 0},
                "analizado": False,
                "error": str(error)
            }
        )