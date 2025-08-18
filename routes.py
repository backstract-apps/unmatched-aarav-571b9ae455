from fastapi import APIRouter, Request, Depends, HTTPException, UploadFile,Query, Form
from sqlalchemy.orm import Session
from typing import List,Annotated
import service, models, schemas
from fastapi import Query
from database import SessionLocal, engine

models.Base.metadata.create_all(bind=engine)

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.get('/helloaskas')
async def get_helloaskas(db: Session = Depends(get_db)):
    try:
        return await service.get_helloaskas(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/teasting-router')
async def get_teasting_router(hellaoa: Annotated[str, Query(max_length=100)], headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_teasting_router(db, hellaoa, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_lots/id')
async def get_parking_lots_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_lots_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_lots/')
async def post_parking_lots(raw_data: schemas.PostParkingLots, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_lots(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_lots/id/')
async def put_parking_lots_id(raw_data: schemas.PutParkingLotsId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_lots_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_lots/id')
async def delete_parking_lots_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_lots_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/')
async def get_parking_spaces(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_spaces/id')
async def get_parking_spaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_spaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_spaces/')
async def post_parking_spaces(raw_data: schemas.PostParkingSpaces, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_spaces(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_spaces/id/')
async def put_parking_spaces_id(raw_data: schemas.PutParkingSpacesId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_spaces_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_spaces/id')
async def delete_parking_spaces_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_spaces_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/')
async def get_vehicles(db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/vehicles/id')
async def get_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/vehicles/id/')
async def put_vehicles_id(raw_data: schemas.PutVehiclesId, db: Session = Depends(get_db)):
    try:
        return await service.put_vehicles_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/vehicles/id')
async def delete_vehicles_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_vehicles_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_events/')
async def get_parking_events(db: Session = Depends(get_db)):
    try:
        return await service.get_parking_events(db)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_events/id')
async def get_parking_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.put('/parking_events/id/')
async def put_parking_events_id(raw_data: schemas.PutParkingEventsId, db: Session = Depends(get_db)):
    try:
        return await service.put_parking_events_id(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.delete('/parking_events/id')
async def delete_parking_events_id(id: int, db: Session = Depends(get_db)):
    try:
        return await service.delete_parking_events_id(db, id)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/parking_events/')
async def post_parking_events(raw_data: schemas.PostParkingEvents, db: Session = Depends(get_db)):
    try:
        return await service.post_parking_events(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.get('/parking_lots/')
async def get_parking_lots(headers: Request, db: Session = Depends(get_db)):
    try:
        return await service.get_parking_lots(db, headers)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

@router.post('/vehicles/')
async def post_vehicles(raw_data: schemas.PostVehicles, db: Session = Depends(get_db)):
    try:
        return await service.post_vehicles(db, raw_data)
    except HTTPException:
        raise
    except Exception as e:
        raise HTTPException(500, str(e))

