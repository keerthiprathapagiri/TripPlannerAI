from fastapi import APIRouter, Request, Form
from fastapi.responses import HTMLResponse
from fastapi.templating import Jinja2Templates
from langchain_core.messages import HumanMessage
from graph.workflow import build_workflow

router = APIRouter()
templates = Jinja2Templates(directory="templates")


@router.get("/", response_class=HTMLResponse)
def home(request: Request):
    return templates.TemplateResponse(
        "index.html",
        {"request": request, "itinerary": None}
    )


@router.post("/generate", response_class=HTMLResponse)
def generate_itinerary(
    request: Request,
    city: str = Form(...),
    interests: str = Form(...),
    days: str = Form(...)
):
    app = build_workflow()

    state = {
        "messages": [HumanMessage(content="Plan a day trip")],
        "city": city,
        "interests": [i.strip() for i in interests.split(",")],
        "itinerary": "",
    }

    final_state = None
    for output in app.stream(state):
        for _, value in output.items():
            final_state = value

    return templates.TemplateResponse(
        "index.html",
        {
            "request": request,
            "itinerary": final_state["itinerary"],
            "city": city,
            "interests": interests,
        }
    )
