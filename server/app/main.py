from fastapi import FastAPI, File, UploadFile
from fastapi.middleware.cors import CORSMiddleware

from .categorize import categorize
from .insights import monthly_totals, spend_by_category, suggestions
from .parse import parse_csv

app = FastAPI(title="finance-tracker")
app.add_middleware(
    CORSMiddleware, allow_origins=["*"], allow_methods=["*"], allow_headers=["*"]
)

_txns = []  # in-memory; swap for a DB in production


@app.post("/import")
async def import_csv(file: UploadFile = File(...)):
    global _txns
    text = (await file.read()).decode("utf-8", errors="ignore")
    _txns = categorize(parse_csv(text))
    return {"imported": len(_txns), "transactions": [t.__dict__ for t in _txns]}


@app.get("/summary")
def summary():
    return {
        "by_category": spend_by_category(_txns),
        "by_month": monthly_totals(_txns),
    }


@app.get("/suggestions")
def get_suggestions():
    return {"suggestions": suggestions(_txns)}
