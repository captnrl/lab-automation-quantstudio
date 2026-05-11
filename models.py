from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey
from sqlalchemy.orm import declarative_base, relationship
import datetime

Base = declarative_base()

class Device(Base):
    __tablename__ = 'device'
    id = Column(Integer, primary_key=True)
    name = Column(String(50), nullable=False)
    serial_number = Column(String(50), unique=True)

class Measurement(Base):
    __tablename__ = 'measurements'
    id = Column(Integer, primary_key=True)
    device_id = Column(Integer, ForeignKey('device.id'))
    value = Column(Float, nullable=False)
    # Tvoj zahtevan format: [hhmmssddmmllll]
    timestamp_custom = Column(String(14), nullable=False) 
    # Standardni timestamp za lažje sortiranje v bazi
    created_at = Column(DateTime, default=datetime.datetime.utcnow)

class Log(Base):
    __tablename__ = 'logs'
    id = Column(Integer, primary_key=True)
    level = Column(String(10))  # INFO, ERROR, RETRY
    message = Column(String(500))
    retry_count = Column(Integer, default=0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)