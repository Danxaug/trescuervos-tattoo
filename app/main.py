from fastapi import FastAPI
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from pathlib import Path

app = FastAPI()

# Montar archivos estáticos desde la raíz del proyecto
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/", response_class=HTMLResponse)
async def read_root():
    # Usar ruta absoluta desde la raíz del proyecto
    html_path = Path("/var/task/templates/public/index.html")
    if not html_path.exists():
        # Fallback para desarrollo local
        html_path = Path(__file__).parent.parent / "templates" / "public" / "index.html"
    return HTMLResponse(content=html_path.read_text(encoding="utf-8"))

@app.get("/booking", response_class=HTMLResponse)
async def booking():
    return HTMLResponse(content="<h1 style='color:#c9a961;text-align:center;margin-top:50px;'>Próximamente</h1>")
