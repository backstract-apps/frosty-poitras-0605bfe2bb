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
        return None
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


async def put_media_id(db: Session, raw_data: schemas.PutMediaId):
    id: int = raw_data.id
    event_id: int = raw_data.event_id
    uploader_id: int = raw_data.uploader_id
    file_url: str = raw_data.file_url
    media_type: str = raw_data.media_type
    date_taken_dt: str = convert_to_datetime(raw_data.date_taken_dt)

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))
    media_edited_record = query.first()

    if media_edited_record:
        for key, value in {
            "id": id,
            "event_id": event_id,
            "file_url": file_url,
            "media_type": media_type,
            "uploader_id": uploader_id,
            "date_taken_dt": date_taken_dt,
        }.items():
            setattr(media_edited_record, key, value)

        db.commit()
        db.refresh(media_edited_record)

        media_edited_record = (
            media_edited_record.to_dict()
            if hasattr(media_edited_record, "to_dict")
            else vars(media_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_edited_record": media_edited_record},
    }
    return res


async def delete_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        media_deleted = record_to_delete.to_dict()
    else:
        media_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_deleted": media_deleted},
    }
    return res


async def get_likes(db: Session):

    query = db.query(models.Likes)

    likes_all = query.all()
    likes_all = (
        [new_data.to_dict() for new_data in likes_all] if likes_all else likes_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_all": likes_all},
    }
    return res


async def get_media(db: Session):

    query = db.query(models.Media)

    media_all = query.all()
    media_all = (
        [new_data.to_dict() for new_data in media_all] if media_all else media_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_all": media_all},
    }
    return res


async def get_comments(db: Session):

    query = db.query(models.Comments)

    comments_all = query.all()
    comments_all = (
        [new_data.to_dict() for new_data in comments_all]
        if comments_all
        else comments_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_all": comments_all},
    }
    return res


async def get_events(db: Session):

    query = db.query(models.Events)

    events_all = query.all()
    events_all = (
        [new_data.to_dict() for new_data in events_all] if events_all else events_all
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_all": events_all},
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


async def get_likes_user_id(db: Session, user_id: int):

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.user_id == user_id))

    likes_one = query.first()

    likes_one = (
        (likes_one.to_dict() if hasattr(likes_one, "to_dict") else vars(likes_one))
        if likes_one
        else likes_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_one": likes_one},
    }
    return res


async def get_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    events_one = query.first()

    events_one = (
        (events_one.to_dict() if hasattr(events_one, "to_dict") else vars(events_one))
        if events_one
        else events_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_one": events_one},
    }
    return res


async def post_events(db: Session, raw_data: schemas.PostEvents):
    host_id: int = raw_data.host_id
    event_name: str = raw_data.event_name
    event_date_dt: datetime.date = convert_to_datetime(raw_data.event_date_dt)
    access_code: str = raw_data.access_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "host_id": host_id,
        "event_name": event_name,
        "access_code": access_code,
        "created_at_dt": created_at_dt,
        "event_date_dt": event_date_dt,
    }
    new_events = models.Events(**record_to_be_added)
    db.add(new_events)
    db.commit()
    db.refresh(new_events)
    events_inserted_record = new_events.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_inserted_record": events_inserted_record},
    }
    return res


async def get_media_id(db: Session, id: int):

    query = db.query(models.Media)
    query = query.filter(and_(models.Media.id == id))

    media_one = query.first()

    media_one = (
        (media_one.to_dict() if hasattr(media_one, "to_dict") else vars(media_one))
        if media_one
        else media_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_one": media_one},
    }
    return res


async def get_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    comments_one = query.first()

    comments_one = (
        (
            comments_one.to_dict()
            if hasattr(comments_one, "to_dict")
            else vars(comments_one)
        )
        if comments_one
        else comments_one
    )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_one": comments_one},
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


async def post_likes(db: Session, raw_data: schemas.PostLikes):
    user_id: int = raw_data.user_id
    media_id: int = raw_data.media_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "user_id": user_id,
        "media_id": media_id,
        "created_at_dt": created_at_dt,
    }
    new_likes = models.Likes(**record_to_be_added)
    db.add(new_likes)
    db.commit()
    db.refresh(new_likes)
    likes_inserted_record = new_likes.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_inserted_record": likes_inserted_record},
    }
    return res


async def post_media(db: Session, raw_data: schemas.PostMedia):
    event_id: int = raw_data.event_id
    uploader_id: int = raw_data.uploader_id
    file_url: str = raw_data.file_url
    media_type: str = raw_data.media_type
    date_taken_dt: str = convert_to_datetime(raw_data.date_taken_dt)

    record_to_be_added = {
        "event_id": event_id,
        "file_url": file_url,
        "media_type": media_type,
        "uploader_id": uploader_id,
        "date_taken_dt": date_taken_dt,
    }
    new_media = models.Media(**record_to_be_added)
    db.add(new_media)
    db.commit()
    db.refresh(new_media)
    media_inserted_record = new_media.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"media_inserted_record": media_inserted_record},
    }
    return res


async def post_users(db: Session, raw_data: schemas.PostUsers):
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "email": email,
        "display_name": display_name,
        "created_at_dt": created_at_dt,
        "password_hash": password_hash,
    }
    new_users = models.Users(**record_to_be_added)
    db.add(new_users)
    db.commit()
    db.refresh(new_users)
    users_inserted_record = new_users.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"users_inserted_record": users_inserted_record},
    }
    return res


async def post_comments(db: Session, raw_data: schemas.PostComments):
    media_id: int = raw_data.media_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    record_to_be_added = {
        "content": content,
        "user_id": user_id,
        "media_id": media_id,
        "created_at_dt": created_at_dt,
    }
    new_comments = models.Comments(**record_to_be_added)
    db.add(new_comments)
    db.commit()
    db.refresh(new_comments)
    comments_inserted_record = new_comments.to_dict()

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_inserted_record": comments_inserted_record},
    }
    return res


async def put_likes_user_id(db: Session, raw_data: schemas.PutLikesUserId):
    user_id: int = raw_data.user_id
    media_id: int = raw_data.media_id
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.user_id == user_id))
    likes_edited_record = query.first()

    if likes_edited_record:
        for key, value in {
            "user_id": user_id,
            "media_id": media_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(likes_edited_record, key, value)

        db.commit()
        db.refresh(likes_edited_record)

        likes_edited_record = (
            likes_edited_record.to_dict()
            if hasattr(likes_edited_record, "to_dict")
            else vars(likes_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_edited_record": likes_edited_record},
    }
    return res


async def put_events_id(db: Session, raw_data: schemas.PutEventsId):
    id: int = raw_data.id
    host_id: int = raw_data.host_id
    event_name: str = raw_data.event_name
    event_date_dt: datetime.date = convert_to_datetime(raw_data.event_date_dt)
    access_code: str = raw_data.access_code
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))
    events_edited_record = query.first()

    if events_edited_record:
        for key, value in {
            "id": id,
            "host_id": host_id,
            "event_name": event_name,
            "access_code": access_code,
            "created_at_dt": created_at_dt,
            "event_date_dt": event_date_dt,
        }.items():
            setattr(events_edited_record, key, value)

        db.commit()
        db.refresh(events_edited_record)

        events_edited_record = (
            events_edited_record.to_dict()
            if hasattr(events_edited_record, "to_dict")
            else vars(events_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_edited_record": events_edited_record},
    }
    return res


async def put_comments_id(db: Session, raw_data: schemas.PutCommentsId):
    id: int = raw_data.id
    media_id: int = raw_data.media_id
    user_id: int = raw_data.user_id
    content: str = raw_data.content
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))
    comments_edited_record = query.first()

    if comments_edited_record:
        for key, value in {
            "id": id,
            "content": content,
            "user_id": user_id,
            "media_id": media_id,
            "created_at_dt": created_at_dt,
        }.items():
            setattr(comments_edited_record, key, value)

        db.commit()
        db.refresh(comments_edited_record)

        comments_edited_record = (
            comments_edited_record.to_dict()
            if hasattr(comments_edited_record, "to_dict")
            else vars(comments_edited_record)
        )

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_edited_record": comments_edited_record},
    }
    return res


async def put_users_id(db: Session, raw_data: schemas.PutUsersId):
    id: int = raw_data.id
    email: str = raw_data.email
    password_hash: str = raw_data.password_hash
    display_name: str = raw_data.display_name
    created_at_dt: str = convert_to_datetime(raw_data.created_at_dt)

    query = db.query(models.Users)
    query = query.filter(and_(models.Users.id == id))
    users_edited_record = query.first()

    if users_edited_record:
        for key, value in {
            "id": id,
            "email": email,
            "display_name": display_name,
            "created_at_dt": created_at_dt,
            "password_hash": password_hash,
        }.items():
            setattr(users_edited_record, key, value)

        db.commit()
        db.refresh(users_edited_record)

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


async def delete_likes_user_id(db: Session, user_id: int):

    query = db.query(models.Likes)
    query = query.filter(and_(models.Likes.user_id == user_id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        likes_deleted = record_to_delete.to_dict()
    else:
        likes_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"likes_deleted": likes_deleted},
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


async def delete_events_id(db: Session, id: int):

    query = db.query(models.Events)
    query = query.filter(and_(models.Events.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        events_deleted = record_to_delete.to_dict()
    else:
        events_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"events_deleted": events_deleted},
    }
    return res


async def delete_comments_id(db: Session, id: int):

    query = db.query(models.Comments)
    query = query.filter(and_(models.Comments.id == id))

    record_to_delete = query.first()
    if record_to_delete:
        db.delete(record_to_delete)
        db.commit()
        comments_deleted = record_to_delete.to_dict()
    else:
        comments_deleted = record_to_delete

    res = {
        "status": 200,
        "message": "This is the default message.",
        "data": {"comments_deleted": comments_deleted},
    }
    return res
