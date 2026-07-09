from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Activities(BaseModel):
    user_id: int
    event_type: str
    event_payload: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadActivities(BaseModel):
    user_id: int
    event_type: str
    event_payload: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Profiles(BaseModel):
    user_id: int
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: Optional[str]=None


class ReadProfiles(BaseModel):
    user_id: int
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: Optional[str]=None
    class Config:
        from_attributes = True


class Stats(BaseModel):
    user_id: int
    metric_key: str
    metric_value: float
    recorded_at_dt: Optional[Any]=None


class ReadStats(BaseModel):
    user_id: int
    metric_key: str
    metric_value: float
    recorded_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Subscriptions(BaseModel):
    user_id: int
    plan: str
    status: str
    stripe_customer_id: Optional[str]=None
    stripe_subscription_id: Optional[str]=None
    current_period_end_dt: Optional[Any]=None


class ReadSubscriptions(BaseModel):
    user_id: int
    plan: str
    status: str
    stripe_customer_id: Optional[str]=None
    stripe_subscription_id: Optional[str]=None
    current_period_end_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Users(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: str
    password: str
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostActivities(BaseModel):
    user_id: Union[int, float] = Field(...)
    event_type: str = Field(..., max_length=100)
    event_payload: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=255)
    password: str = Field(..., max_length=255)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutActivitiesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    event_type: str = Field(..., max_length=100)
    event_payload: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostSubscriptions(BaseModel):
    user_id: Union[int, float] = Field(...)
    plan: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    stripe_customer_id: Optional[str]=None
    stripe_subscription_id: Optional[str]=None
    current_period_end_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutSubscriptionsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    plan: str = Field(..., max_length=50)
    status: str = Field(..., max_length=50)
    stripe_customer_id: Optional[str]=None
    stripe_subscription_id: Optional[str]=None
    current_period_end_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProfiles(BaseModel):
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostStats(BaseModel):
    user_id: Union[int, float] = Field(...)
    metric_key: str = Field(..., max_length=100)
    metric_value: Any = Field(...)
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutStatsId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    metric_key: str = Field(..., max_length=100)
    metric_value: Any = Field(...)
    recorded_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProfilesId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: Union[int, float] = Field(...)
    name: Optional[str]=None
    avatar_url: Optional[str]=None
    role: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for get_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteActivitiesIdQueryParams(BaseModel):
    """Query parameter validation for delete_activities_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for get_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProfilesIdQueryParams(BaseModel):
    """Query parameter validation for get_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetStatsIdQueryParams(BaseModel):
    """Query parameter validation for get_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteSubscriptionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_subscriptions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProfilesIdQueryParams(BaseModel):
    """Query parameter validation for delete_profiles_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteStatsIdQueryParams(BaseModel):
    """Query parameter validation for delete_stats_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
