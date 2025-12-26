from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    location_city: Optional[str]=None
    is_admin: Optional[int]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    location_city: Optional[str]=None
    is_admin: Optional[int]=None
    class Config:
        from_attributes = True


class Registrations(BaseModel):
    user_id: Optional[int]=None
    confirmation_code: Optional[str]=None
    draw_status: Optional[str]=None
    is_eligible: Optional[int]=None
    created_at_dt: Optional[Any]=None


class ReadRegistrations(BaseModel):
    user_id: Optional[int]=None
    confirmation_code: Optional[str]=None
    draw_status: Optional[str]=None
    is_eligible: Optional[int]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class ProgramSettings(BaseModel):
    setting_key: Optional[str]=None
    setting_value: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadProgramSettings(BaseModel):
    setting_key: Optional[str]=None
    setting_value: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutRegistrationsId(BaseModel):
    id: int = Field(...)
    user_id: Optional[int]=None
    confirmation_code: Optional[str]=None
    draw_status: Optional[str]=None
    is_eligible: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    location_city: Optional[str]=None
    is_admin: Optional[int]=None

    class Config:
        from_attributes = True



class PostRegistrations(BaseModel):
    user_id: Optional[int]=None
    confirmation_code: Optional[str]=None
    draw_status: Optional[str]=None
    is_eligible: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProgramSettings(BaseModel):
    setting_key: Optional[str]=None
    setting_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    first_name: Optional[str]=None
    location_city: Optional[str]=None
    is_admin: Optional[int]=None

    class Config:
        from_attributes = True



class PutProgramSettingsId(BaseModel):
    id: int = Field(...)
    setting_key: Optional[str]=None
    setting_value: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProgramSettingsIdQueryParams(BaseModel):
    """Query parameter validation for get_program_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for get_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProgramSettingsIdQueryParams(BaseModel):
    """Query parameter validation for delete_program_settings_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteRegistrationsIdQueryParams(BaseModel):
    """Query parameter validation for delete_registrations_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
