from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import HTMLResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from fastapi import Request
from pydantic import BaseModel
import pandas as pd
import joblib

app = FastAPI()

# allow frontend requests
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# load ML models
model_pkg = None
model_ps = None

# static + template folders
app.mount("/static", StaticFiles(directory="static"), name="static")
templates = Jinja2Templates(directory="templates")


class StudentData(BaseModel):

    branch: str
    college_tier: str

    cgpa: float
    coding_skills: float
    dsa_score: float
    aptitude_score: float
    communication_skills: float

    internships: int
    projects_count: int
    hackathons: int


# homepage
@app.get("/", response_class=HTMLResponse)
def home(request: Request):

    return templates.TemplateResponse(
        "index.html",
        {"request": request}
    )


# prediction API
@app.post("/predict")
def predict(data: StudentData):

    global model_pkg, model_ps

    if model_pkg is None:
        model_pkg = joblib.load("pipeforpkg.pkl")

    if model_ps is None:
        model_ps = joblib.load("pipeforps.pkl")

    df = pd.DataFrame({
        "branch": [data.branch],
        "college_tier": [data.college_tier],
        "cgpa": [data.cgpa],
        "coding_skills": [data.coding_skills],
        "dsa_score": [data.dsa_score],
        "aptitude_score": [data.aptitude_score],
        "communication_skills": [data.communication_skills],
        "internships": [data.internships],
        "projects_count": [data.projects_count],
        "hackathons": [data.hackathons],
    })

    placement_prob = model_ps.predict_proba(df)[0][1]

    if placement_prob < 0.5:
        return {
            "placement_chance": round(placement_prob * 100, 2),
            "prediction": "Not Placed"
        }

    package = model_pkg.predict(df)[0]

    return {
        "placement_chance": round(placement_prob * 100, 2),
        "prediction": round(float(package), 2)
    }
