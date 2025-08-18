from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class ParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None


class ReadParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingSpaces(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_occupied: Optional[int]=None


class ReadParkingSpaces(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_occupied: Optional[int]=None
    class Config:
        from_attributes = True


class Vehicles(BaseModel):
    license_plate_number: Optional[str]=None


class ReadVehicles(BaseModel):
    license_plate_number: Optional[str]=None
    class Config:
        from_attributes = True


class ParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None


class ReadParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    entry_time: Optional[Any]=None
    exit_time: Optional[Any]=None
    class Config:
        from_attributes = True




class PostParkingLots(BaseModel):
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingLotsId(BaseModel):
    id: Optional[int]=None
    name: Optional[str]=None
    location: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingSpaces(BaseModel):
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PutParkingSpacesId(BaseModel):
    id: Optional[int]=None
    parking_lot_id: Optional[int]=None
    spot_number: Optional[str]=None
    is_occupied: Optional[int]=None

    class Config:
        from_attributes = True



class PutVehiclesId(BaseModel):
    id: Optional[int]=None
    license_plate_number: Optional[str]=None

    class Config:
        from_attributes = True



class PutParkingEventsId(BaseModel):
    id: Optional[int]=None
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostParkingEvents(BaseModel):
    vehicle_id: Optional[int]=None
    parking_space_id: Optional[int]=None
    entry_time: Optional[str]=None
    exit_time: Optional[str]=None

    class Config:
        from_attributes = True



class PostVehicles(BaseModel):
    license_plate_number: Optional[str]=None

    class Config:
        from_attributes = True

