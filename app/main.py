from fastapi import FastAPI, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

static_dir = Path(__file__).parent.parent / "static"
app.mount("/static", StaticFiles(directory=str(static_dir)), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    html_path = Path(__file__).parent.parent / "templates" / "public" / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))

@app.get("/booking", response_class=HTMLResponse)
async def booking():
    return HTMLResponse(content="<h1 style='color:#c9a961;text-align:center;margin-top:50px;font-family:sans-serif;'>Página de reservas próximamente</h1>")
