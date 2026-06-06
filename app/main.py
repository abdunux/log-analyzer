from fastapi import FastAPI, UploadFile, File, Request
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
import shutil
import os
from app.analyzer import analyze_logs

# create FastAPI application
app = FastAPI(title = "log analyzer ai")
app.mount("/static", StaticFiles(directory="static"), name="static")
# dire a FastAPI ou sint les templates html
templates = Jinja2Templates(directory="templates")

# route principale - afficher la page dacceuil
@app.get("/", response_class=HTMLResponse)
async def home(request: Request):
    return templates.TemplateResponse(
        request=request,
        name="index.html"
    )

# route danalyse - recoit le fichier et retourne lanalyse
@app.post("/analyze")
async def analyze(file: UploadFile = File(...)):

    #1. sauvegarder le fichier uploade temporairement
    temp_path = f"data/uploaded_{file.filename}"
    with open(temp_path, "wb") as buffer:
        shutil.copyfileobj(file.file, buffer)
    
    #2. analyser le fichier avec notre outil
    rapport = analyze_logs(temp_path)

    #3. supprimer le fichier temporaire
    os.remove(temp_path)

    #4 retourner le rapport
    return{"rapport": rapport}

# route pour analyser le fichier dexemple
@app.get("/sample")
async def sample():
    rapport = analyze_logs("data/sample.log")
    return {"rapport": rapport}
