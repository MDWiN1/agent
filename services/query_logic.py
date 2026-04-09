from models import db_model_onoff,db_model_availability
from fastapi import HTTPException
from sqlalchemy import func, case, extract


def get_off_by_date(db, tanggal):
    data_off = (
        db.query(db_model_onoff.onoff)
        .filter(
            db_model_onoff.onoff.status_onoff == "OFF",
            db_model_onoff.onoff.tanggal == tanggal
        )
        .all()
    )

    return {
        "tanggal": tanggal,
        "total_off": len(data_off),
        "stations_off": [(row.name_station, row.id_station) for row in data_off],
        # "detail": [
        #     {
        #         "id_station": row.id_station,
        #         "name_station": row.name_station,
        #         "type_station": row.type_station
        #     }
        #     for row in data_off
        # ]
    }


def get_data_latest_site(db, id_station):
    data_latest_site = (db.query(db_model_onoff.onoff).
                        filter(db_model_onoff.onoff.id_station == id_station).
                        order_by(db_model_onoff.onoff.tanggal.desc()).first())
    return data_latest_site


def get_on_percentage_site_month(db, id_station: str, year: int, month: int):
    if month < 1 or month > 12:
        raise HTTPException(status_code=400, detail="month harus 1-12")

    result = (
        db.query(
            db_model_onoff.onoff.name_station,
            func.count().label("total"),
            func.sum(
                case(
                    (db_model_onoff.onoff.status_onoff == "ON", 1),
                    else_=0
                )
            ).label("total_on")
        )
        .filter(
            db_model_onoff.onoff.id_station == id_station,
            extract("year", db_model_onoff.onoff.tanggal) == year,
            extract("month", db_model_onoff.onoff.tanggal) == month
        )
        .group_by(db_model_onoff.onoff.name_station)
        .first()
    )
    total = result.total or 0
    total_on = result.total_on or 0
    persen = (total_on / total) * 100 if total > 0 else 0

    return {
        "id_station": id_station,
        "name_station": result.name_station,
        "year": year,
        "month": month,
        "total_data": total,
        "total_on": total_on,
        "persentase_on": round(persen, 2)
    }


def get_data_percentage_site(db, id_station, tanggal):
    data_percentage = (db.query(db_model_availability.onoff).
                        filter(db_model_availability.onoff.id_station == id_station,
                               db_model_availability.onoff.tanggal == tanggal).all())
    return data_percentage