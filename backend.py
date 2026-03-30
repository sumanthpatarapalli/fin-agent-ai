from fastapi import FastAPI
from pydantic import BaseModel
from fastapi.middleware.cors import CORSMiddleware
from main import run_fin_agent

app = FastAPI()

# ✅ CORS (VERY IMPORTANT)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class CompanyRequest(BaseModel):
    company: str

@app.get("/")
def home():
    return {"message": "Fin-Agent AI Backend Running 🚀"}

@app.post("/analyze")
def analyze(data: CompanyRequest):
    result = run_fin_agent(data.company)
    return {"result": result}