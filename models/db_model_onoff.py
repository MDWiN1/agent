from sqlalchemy import Column, Integer, String, DATE, TEXT
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class onoff(Base):
    __tablename__ = "statusonoff"

    id = Column(Integer, primary_key=True, index=True)
    upt_penanggung_jawab = Column(TEXT)
    type_station = Column(String)
    id_station = Column(String)
    name_station = Column(String)
    kode_propinsi = Column(String)
    id_kota = Column(String)
    nama_kota = Column(String)
    tanggal = Column(DATE)
    status_onoff = Column(String)