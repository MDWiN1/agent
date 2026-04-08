from sqlalchemy import Column, Integer, String, DATE, TEXT
from sqlalchemy.ext.declarative import declarative_base

Base = declarative_base()

class onoff(Base):
    __tablename__ = "availability"

    id = Column(Integer, primary_key=True, index=True)
    id_station = Column(String)
    name_station = Column(String)
    type_station = Column(String)
    tanggal = Column(DATE)
    persen_on = Column(Integer)
    upt_penanggung_jawab = Column(TEXT)
    region = Column(String)
    nama_propinsi = Column(String)
    kode_bmkkg = Column(String)
    kode_propinsi = Column(String)
    id_kota = Column(String)
    nama_kota = Column(String)