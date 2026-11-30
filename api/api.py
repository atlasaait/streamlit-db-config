import json
from pathlib import Path
from fastapi import FastAPI
import streamlit

app = FastAPI()
DATA = Path("database/data.json")
TEST = Path("database/test.json")

@app.get("/vente")
def vente_produits():
    return json.loads(DATA.read_text(encoding="utf-8"))[vente_produits]

@app.get("/test")
def test_affichage():
    return json.loads(TEST.read_text(encoding="utf-8"))[test_affichage]