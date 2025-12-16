from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple

import re

class Users(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Events(BaseModel):
    host_id: Optional[int]=None
    event_name: Optional[str]=None
    event_date_dt: Optional[datetime.date]=None
    access_code: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadEvents(BaseModel):
    host_id: Optional[int]=None
    event_name: Optional[str]=None
    event_date_dt: Optional[datetime.date]=None
    access_code: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Media(BaseModel):
    event_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    date_taken_dt: Optional[Any]=None


class ReadMedia(BaseModel):
    event_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    date_taken_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Comments(BaseModel):
    media_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadComments(BaseModel):
    media_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Likes(BaseModel):
    user_id: int
    media_id: int
    created_at_dt: Optional[Any]=None


class ReadLikes(BaseModel):
    user_id: int
    media_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PutMediaId(BaseModel):
    id: int = Field(...)
    event_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    date_taken_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostEvents(BaseModel):
    host_id: Optional[int]=None
    event_name: Optional[str]=None
    event_date_dt: Optional[Any]=None
    access_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostLikes(BaseModel):
    user_id: int = Field(...)
    media_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostMedia(BaseModel):
    event_id: Optional[int]=None
    uploader_id: Optional[int]=None
    file_url: Optional[str]=None
    media_type: Optional[str]=None
    date_taken_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostComments(BaseModel):
    media_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutLikesUserId(BaseModel):
    user_id: int = Field(...)
    media_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutEventsId(BaseModel):
    id: int = Field(...)
    host_id: Optional[int]=None
    event_name: Optional[str]=None
    event_date_dt: Optional[Any]=None
    access_code: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCommentsId(BaseModel):
    id: int = Field(...)
    media_id: Optional[int]=None
    user_id: Optional[int]=None
    content: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: int = Field(...)
    email: Optional[str]=None
    password_hash: Optional[str]=None
    display_name: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class DeleteMediaIdQueryParams(BaseModel):
    """Query parameter validation for delete_media_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetLikesUserIdQueryParams(BaseModel):
    """Query parameter validation for get_likes_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class GetEventsIdQueryParams(BaseModel):
    """Query parameter validation for get_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetMediaIdQueryParams(BaseModel):
    """Query parameter validation for get_media_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCommentsIdQueryParams(BaseModel):
    """Query parameter validation for get_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteLikesUserIdQueryParams(BaseModel):
    """Query parameter validation for delete_likes_user_id"""
    user_id: int = Field(..., ge=1, description="User Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteEventsIdQueryParams(BaseModel):
    """Query parameter validation for delete_events_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCommentsIdQueryParams(BaseModel):
    """Query parameter validation for delete_comments_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
