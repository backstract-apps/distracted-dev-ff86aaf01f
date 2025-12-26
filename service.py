from sqlalchemy.orm import Session, aliased
from database import SessionLocal
from sqlalchemy import and_, or_
from typing import *
from fastapi import Request, UploadFile, HTTPException
import models, schemas
import boto3
import jwt
from datetime import datetime
import requests
import math
import random
import asyncio
from pathlib import Path


def convert_to_datetime(date_string):
    if date_string is None:
        return datetime.now()
    from fastapi import HTTPException

    if "T" in date_string:
        try:
            return datetime.fromisoformat(date_string.replace("Z", "+00:00"))
        except ValueError:
            date_part = date_string.split("T")[0]
            try:
                return datetime.strptime(date_part, "%Y-%m-%d")
            except ValueError:
                raise HTTPException(
                    status_code=422,
                    detail=f"Improper format in datetime: {date_string}",
                )
    else:
        try:
            return datetime.strptime(date_string, "%Y-%m-%d")
        except ValueError:
            raise HTTPException(
                status_code=422, detail=f"Improper format in datetime: {date_string}"
            )


async def put_registrations_id(db: Session, raw_data: schemas.PutRegistrationsId):
    id: int = raw_data.id
    user_id: int = raw_data.user_id
    confirmation_code: str = raw_data.confirmation_code
    draw_status: str = raw_data.draw_status
    is_eligible: int = raw_data.is_eligible
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))
    registrations_edited_record = query.first()

    if registrations_edited_record:
        for key, value in {
            "id": id,
            "user_id": user_id,
            "draw_status": draw_status,
            "is_eligible": is_eligible,
            "created_at_dt": created_at_dt,
            "confirmation_code": confirmation_code,
        }.items():
            setattr(registrations_edited_record, key, value)

        db.commit()

        # db.refresh(registrations_edited_record)

        registrations_edited_record = (
            registrations_edited_record.to_dict()
            if hasattr(registrations_edited_record, "to_dict")
            else vars(registrations_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_edited_record": registrations_edited_record},
    }
    return res


async def get_registrations(db: Session):

    query = db.query(models.Registrations)

    registrations_all = query.all()
    registrations_all = (
        [new_data.to_dict() for new_data in registrations_all]
        if registrations_all
        else registrations_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_all": registrations_all},
    }
    return res


async def get_users(db: Session):

    query = db.query(models.Users)

    users_all = query.all()
    users_all = (
        [new_data.to_dict() for new_data in users_all] if users_all else users_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_all": users_all},
    }
    return res


async def get_program_settings(db: Session):

    query = db.query(models.ProgramSettings)

    program_settings_all = query.all()
    program_settings_all = (
        [new_data.to_dict() for new_data in program_settings_all]
        if program_settings_all
        else program_settings_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"program_settings_all": program_settings_all},
    }
    return res


async def get_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    users_one = query.first()

    users_one = (
        (users_one.to_dict() if hasattr(users_one, "to_dict") else vars(users_one))
        if users_one
        else users_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_one": users_one},
    }
    return res


async def get_program_settings_id(db: Session, id: int):

    query = db.query(models.ProgramSettings)
    query = query.filter(and_(models.ProgramSettings.id == id))

    program_settings_one = query.first()

    program_settings_one = (
        (
            program_settings_one.to_dict()
            if hasattr(program_settings_one, "to_dict")
            else vars(program_settings_one)
        )
        if program_settings_one
        else program_settings_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"program_settings_one": program_settings_one},
    }
    return res


async def get_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    registrations_one = query.first()

    registrations_one = (
        (
            registrations_one.to_dict()
            if hasattr(registrations_one, "to_dict")
            else vars(registrations_one)
        )
        if registrations_one
        else registrations_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_one": registrations_one},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    location_city: str = raw_data.location_city
    is_admin: int = raw_data.is_admin

    record_to_be_added = {
        "email": email,
        "is_admin": is_admin,
        "first_name": first_name,
        "location_city": location_city,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    # db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_registrations(db: Session, raw_data: schemas.PostRegistrations):
    user_id: int = raw_data.user_id
    confirmation_code: str = raw_data.confirmation_code
    draw_status: str = raw_data.draw_status
    is_eligible: int = raw_data.is_eligible
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "draw_status": draw_status,
        "is_eligible": is_eligible,
        "created_at_dt": created_at_dt,
        "confirmation_code": confirmation_code,
    }
    new_registrations = models.Registrations(**record_to_be_added)
    db.add(new_registrations)
    db.commit()
    # db.refresh(new_registrations)
    registrations_inserted_record = new_registrations.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_inserted_record": registrations_inserted_record},
    }
    return res


async def post_program_settings(db: Session, raw_data: schemas.PostProgramSettings):
    setting_key: str = raw_data.setting_key
    setting_value: str = raw_data.setting_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "setting_key": setting_key,
        "created_at_dt": created_at_dt,
        "setting_value": setting_value,
    }
    new_program_settings = models.ProgramSettings(**record_to_be_added)
    db.add(new_program_settings)
    db.commit()
    # db.refresh(new_program_settings)
    program_settings_inserted_record = new_program_settings.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"program_settings_inserted_record": program_settings_inserted_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    first_name: str = raw_data.first_name
    location_city: str = raw_data.location_city
    is_admin: int = raw_data.is_admin

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "is_admin": is_admin,
            "first_name": first_name,
            "location_city": location_city,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()

        # db.refresh(users_edited_record)

        users_edited_record = (
            users_edited_record.to_dict()
            if hasattr(users_edited_record, "to_dict")
            else vars(users_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_edited_record": users_edited_record},
    }
    return res


async def put_program_settings_id(db: Session, raw_data: schemas.PutProgramSettingsId):
    id: int = raw_data.id
    setting_key: str = raw_data.setting_key
    setting_value: str = raw_data.setting_value
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.ProgramSettings)
    query = query.filter(and_(models.ProgramSettings.id == id))
    program_settings_edited_record = query.first()

    if program_settings_edited_record:
        for key, value in {
            "id": id,
            "setting_key": setting_key,
            "created_at_dt": created_at_dt,
            "setting_value": setting_value,
        }.items():
            setattr(program_settings_edited_record, key, value)

        db.commit()

        # db.refresh(program_settings_edited_record)

        program_settings_edited_record = (
            program_settings_edited_record.to_dict()
            if hasattr(program_settings_edited_record, "to_dict")
            else vars(program_settings_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"program_settings_edited_record": program_settings_edited_record},
    }
    return res


async def delete_users_id(db: Session, id: int):

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        users_deleted = record_to_delete.to_dict()
    else:
        users_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_deleted": users_deleted},
    }
    return res


async def delete_program_settings_id(db: Session, id: int):

    query = db.query(models.ProgramSettings)
    query = query.filter(and_(models.ProgramSettings.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        program_settings_deleted = record_to_delete.to_dict()
    else:
        program_settings_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"program_settings_deleted": program_settings_deleted},
    }
    return res


async def delete_registrations_id(db: Session, id: int):

    query = db.query(models.Registrations)
    query = query.filter(and_(models.Registrations.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        registrations_deleted = record_to_delete.to_dict()
    else:
        registrations_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"registrations_deleted": registrations_deleted},
    }
    return res
