from fastapi import FastAPI, Depends
from models import db_model_onoff, db_model_availability
from db.db_connect import engine, get_db
from sqlalchemy.orm import Session
from datetime import date
from services.query_logic import get_off_by_date, get_data_latest_site, get_on_percentage_site_month, get_data_percentage_site

db_model_onoff.Base.metadata.create_all(bind=engine)
db_model_availability.Base.metadata.create_all(bind=engine)

app = FastAPI(title="Monitoring")

## Home ##
@app.get("/")
def home():
    return{"message": "home"}

## Data time now
@app.get("/off/{tanggal}")
def get_data_off(tanggal: date, db: Session = Depends(get_db)):
    return get_off_by_date(db, tanggal)

## Data Latest PerSite ##
@app.get("/latest/{id_station}")
def get_data_latest(id_station: str, db: Session = Depends(get_db)):
    return get_data_latest_site(db, id_station)

## Data bulanan
@app.get("/percentage/on/{id_station}/monthly")
def api_get_on_percentage_site_month(
    id_station: str,
    year: int,
    month: int,
    db: Session = Depends(get_db)
):
    return get_on_percentage_site_month(db, id_station, year, month)

## Data Persentase alat
@app.get("/percentage/data/{id_station}")
def get_data_percentage(id_station: str,tanggal: date, db: Session = Depends(get_db)):
    return get_data_percentage_site(db, id_station, tanggal)
