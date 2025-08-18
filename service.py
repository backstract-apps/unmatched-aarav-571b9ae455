from sqlalchemy.orm import Session, aliased
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


async def get_helloaskas(db: Session):

    res = {
        "status": 202,
        "message": "The request was successful and the server responded with the requested resource.",
        "data": {},
    }
    return res


async def get_teasting_router(db: Session, hellaoa: str, request: Request):
    header_hello: str = request.headers.get("header-hello")

    res = {}
    return res


async def get_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    parking_lots_one = query.first()

    parking_lots_one = (
        (
            parking_lots_one.to_dict()
            if hasattr(parking_lots_one, "to_dict")
            else vars(parking_lots_one)
        )
        if parking_lots_one
        else parking_lots_one
    )

    res = {
        "parking_lots_one": parking_lots_one,
    }
    return res


async def post_parking_lots(db: Session, raw_data: schemas.PostParkingLots):
    name: str = raw_data.name
    location: str = raw_data.location

    record_to_be_added = {"name": name, "location": location}
    new_parking_lots = models.ParkingLots(**record_to_be_added)
    db.add(new_parking_lots)
    db.commit()
    db.refresh(new_parking_lots)
    parking_lots_inserted_record = new_parking_lots.to_dict()

    res = {
        "parking_lots_inserted_record": parking_lots_inserted_record,
    }
    return res


async def put_parking_lots_id(db: Session, raw_data: schemas.PutParkingLotsId):
    id: int = raw_data.id
    name: str = raw_data.name
    location: str = raw_data.location

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))
    parking_lots_edited_record = query.first()

    if parking_lots_edited_record:
        for key, value in {"id": id, "name": name, "location": location}.items():
            setattr(parking_lots_edited_record, key, value)

        db.commit()
        db.refresh(parking_lots_edited_record)

        parking_lots_edited_record = (
            parking_lots_edited_record.to_dict()
            if hasattr(parking_lots_edited_record, "to_dict")
            else vars(parking_lots_edited_record)
        )
    res = {
        "parking_lots_edited_record": parking_lots_edited_record,
    }
    return res


async def delete_parking_lots_id(db: Session, id: int):

    query = db.query(models.ParkingLots)
    query = query.filter(and_(models.ParkingLots.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_lots_deleted = record_to_delete.to_dict()
    else:
        parking_lots_deleted = record_to_delete
    res = {
        "parking_lots_deleted": parking_lots_deleted,
    }
    return res


async def get_parking_spaces(db: Session):

    query = db.query(models.ParkingSpaces)

    parking_spaces_all = query.all()
    parking_spaces_all = (
        [new_data.to_dict() for new_data in parking_spaces_all]
        if parking_spaces_all
        else parking_spaces_all
    )
    res = {
        "parking_spaces_all": parking_spaces_all,
    }
    return res


async def get_parking_spaces_id(db: Session, id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))

    parking_spaces_one = query.first()

    parking_spaces_one = (
        (
            parking_spaces_one.to_dict()
            if hasattr(parking_spaces_one, "to_dict")
            else vars(parking_spaces_one)
        )
        if parking_spaces_one
        else parking_spaces_one
    )

    res = {
        "parking_spaces_one": parking_spaces_one,
    }
    return res


async def post_parking_spaces(db: Session, raw_data: schemas.PostParkingSpaces):
    parking_lot_id: int = raw_data.parking_lot_id
    spot_number: str = raw_data.spot_number
    is_occupied: int = raw_data.is_occupied

    record_to_be_added = {
        "is_occupied": is_occupied,
        "spot_number": spot_number,
        "parking_lot_id": parking_lot_id,
    }
    new_parking_spaces = models.ParkingSpaces(**record_to_be_added)
    db.add(new_parking_spaces)
    db.commit()
    db.refresh(new_parking_spaces)
    parking_spaces_inserted_record = new_parking_spaces.to_dict()

    res = {
        "parking_spaces_inserted_record": parking_spaces_inserted_record,
    }
    return res


async def put_parking_spaces_id(db: Session, raw_data: schemas.PutParkingSpacesId):
    id: int = raw_data.id
    parking_lot_id: int = raw_data.parking_lot_id
    spot_number: str = raw_data.spot_number
    is_occupied: int = raw_data.is_occupied

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))
    parking_spaces_edited_record = query.first()

    if parking_spaces_edited_record:
        for key, value in {
            "id": id,
            "is_occupied": is_occupied,
            "spot_number": spot_number,
            "parking_lot_id": parking_lot_id,
        }.items():
            setattr(parking_spaces_edited_record, key, value)

        db.commit()
        db.refresh(parking_spaces_edited_record)

        parking_spaces_edited_record = (
            parking_spaces_edited_record.to_dict()
            if hasattr(parking_spaces_edited_record, "to_dict")
            else vars(parking_spaces_edited_record)
        )
    res = {
        "parking_spaces_edited_record": parking_spaces_edited_record,
    }
    return res


async def delete_parking_spaces_id(db: Session, id: int):

    query = db.query(models.ParkingSpaces)
    query = query.filter(and_(models.ParkingSpaces.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_spaces_deleted = record_to_delete.to_dict()
    else:
        parking_spaces_deleted = record_to_delete
    res = {
        "parking_spaces_deleted": parking_spaces_deleted,
    }
    return res


async def get_vehicles(db: Session):

    query = db.query(models.Vehicles)

    vehicles_all = query.all()
    vehicles_all = (
        [new_data.to_dict() for new_data in vehicles_all]
        if vehicles_all
        else vehicles_all
    )
    res = {
        "vehicles_all": vehicles_all,
    }
    return res


async def get_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    vehicles_one = query.first()

    vehicles_one = (
        (
            vehicles_one.to_dict()
            if hasattr(vehicles_one, "to_dict")
            else vars(vehicles_one)
        )
        if vehicles_one
        else vehicles_one
    )

    res = {
        "vehicles_one": vehicles_one,
    }
    return res


async def put_vehicles_id(db: Session, raw_data: schemas.PutVehiclesId):
    id: int = raw_data.id
    license_plate_number: str = raw_data.license_plate_number

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))
    vehicles_edited_record = query.first()

    if vehicles_edited_record:
        for key, value in {
            "id": id,
            "license_plate_number": license_plate_number,
        }.items():
            setattr(vehicles_edited_record, key, value)

        db.commit()
        db.refresh(vehicles_edited_record)

        vehicles_edited_record = (
            vehicles_edited_record.to_dict()
            if hasattr(vehicles_edited_record, "to_dict")
            else vars(vehicles_edited_record)
        )
    res = {
        "vehicles_edited_record": vehicles_edited_record,
    }
    return res


async def delete_vehicles_id(db: Session, id: int):

    query = db.query(models.Vehicles)
    query = query.filter(and_(models.Vehicles.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        vehicles_deleted = record_to_delete.to_dict()
    else:
        vehicles_deleted = record_to_delete
    res = {
        "vehicles_deleted": vehicles_deleted,
    }
    return res


async def get_parking_events(db: Session):

    query = db.query(models.ParkingEvents)

    parking_events_all = query.all()
    parking_events_all = (
        [new_data.to_dict() for new_data in parking_events_all]
        if parking_events_all
        else parking_events_all
    )
    res = {
        "parking_events_all": parking_events_all,
    }
    return res


async def get_parking_events_id(db: Session, id: int):

    query = db.query(models.ParkingEvents)
    query = query.filter(and_(models.ParkingEvents.id == id))

    parking_events_one = query.first()

    parking_events_one = (
        (
            parking_events_one.to_dict()
            if hasattr(parking_events_one, "to_dict")
            else vars(parking_events_one)
        )
        if parking_events_one
        else parking_events_one
    )

    res = {
        "parking_events_one": parking_events_one,
    }
    return res


async def put_parking_events_id(db: Session, raw_data: schemas.PutParkingEventsId):
    id: int = raw_data.id
    vehicle_id: int = raw_data.vehicle_id
    parking_space_id: int = raw_data.parking_space_id
    entry_time: str = raw_data.entry_time
    exit_time: str = raw_data.exit_time

    query = db.query(models.ParkingEvents)
    query = query.filter(and_(models.ParkingEvents.id == id))
    parking_events_edited_record = query.first()

    if parking_events_edited_record:
        for key, value in {
            "id": id,
            "exit_time": exit_time,
            "entry_time": entry_time,
            "vehicle_id": vehicle_id,
            "parking_space_id": parking_space_id,
        }.items():
            setattr(parking_events_edited_record, key, value)

        db.commit()
        db.refresh(parking_events_edited_record)

        parking_events_edited_record = (
            parking_events_edited_record.to_dict()
            if hasattr(parking_events_edited_record, "to_dict")
            else vars(parking_events_edited_record)
        )
    res = {
        "parking_events_edited_record": parking_events_edited_record,
    }
    return res


async def delete_parking_events_id(db: Session, id: int):

    query = db.query(models.ParkingEvents)
    query = query.filter(and_(models.ParkingEvents.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        parking_events_deleted = record_to_delete.to_dict()
    else:
        parking_events_deleted = record_to_delete
    res = {
        "parking_events_deleted": parking_events_deleted,
    }
    return res


async def post_parking_events(db: Session, raw_data: schemas.PostParkingEvents):
    vehicle_id: int = raw_data.vehicle_id
    parking_space_id: int = raw_data.parking_space_id
    entry_time: str = raw_data.entry_time
    exit_time: str = raw_data.exit_time

    record_to_be_added = {
        "exit_time": exit_time,
        "entry_time": entry_time,
        "vehicle_id": vehicle_id,
        "parking_space_id": parking_space_id,
    }
    new_parking_events = models.ParkingEvents(**record_to_be_added)
    db.add(new_parking_events)
    db.commit()
    db.refresh(new_parking_events)
    parking_events_inserted_record = new_parking_events.to_dict()

    res = {
        "status": 200,
        "message": "The request has been successfully processed",
        "dictionary_var": {"asdasd": "vehicle_id"},
        "list_var": None,
        "string_var": entry_time,
        "new_var": parking_events_inserted_record["id"],
    }
    return res


async def get_parking_lots(db: Session, request: Request):
    header_helooas: str = request.headers.get("header-helooas")

    query = db.query(models.ParkingLots)

    parking_lots_all = query.all()
    parking_lots_all = (
        [new_data.to_dict() for new_data in parking_lots_all]
        if parking_lots_all
        else parking_lots_all
    )

    res = {
        "status": 200,
        "message": "The server successfully processed the request, but is returning information from another source.",
        "data": {},
    }
    return res


async def post_vehicles(db: Session, raw_data: schemas.PostVehicles):
    license_plate_number: str = raw_data.license_plate_number

    record_to_be_added = {"license_plate_number": license_plate_number}
    new_vehicles = models.Vehicles(**record_to_be_added)
    db.add(new_vehicles)
    db.commit()
    db.refresh(new_vehicles)
    vehicles_inserted_record = new_vehicles.to_dict()

    res = {
        "status": 200,
        "message": "The request was successful and the server responded with the requested resource.",
        "dictionary_var": {},
        "list_var": None,
        "string_var": None,
        "interger_var": None,
    }
    return res
