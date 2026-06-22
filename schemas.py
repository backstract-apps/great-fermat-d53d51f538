from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Friendships(BaseModel):
    player_id: int
    friend_id: int
    created_at_dt: Optional[Any]=None


class ReadFriendships(BaseModel):
    player_id: int
    friend_id: int
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class GameSessions(BaseModel):
    player_id: int
    word_id: int
    date_played_dt: Any
    guesses_data: Optional[str]=None
    game_status: str
    guess_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None


class ReadGameSessions(BaseModel):
    player_id: int
    word_id: int
    date_played_dt: Any
    guesses_data: Optional[str]=None
    game_status: str
    guess_count: Optional[Union[int, float]]=None
    share_token: Optional[str]=None
    completed_at_dt: Optional[Any]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Players(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None


class ReadPlayers(BaseModel):
    user_id: int
    username: str
    avatar_url: Optional[str]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    updated_at_dt: Optional[Any]=None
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


class Words(BaseModel):
    target_word: str
    scheduled_date_dt: Any
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadWords(BaseModel):
    target_word: str
    scheduled_date_dt: Any
    created_by_admin_id: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostPlayers(BaseModel):
    user_id: Union[int, float] = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    current_streak: Optional[Union[int, float]]=None
    longest_streak: Optional[Union[int, float]]=None
    total_games_played: Optional[Union[int, float]]=None
    total_games_won: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostFriendships(BaseModel):
    player_id: int = Field(...)
    friend_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostWords(BaseModel):
    target_word: str = Field(..., max_length=5)
    scheduled_date_dt: str = Field(..., max_length=100)
    created_by_admin_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutWordsId(BaseModel):
    id: str = Field(..., max_length=100)
    target_word: str = Field(..., max_length=5)
    scheduled_date_dt: str = Field(..., max_length=100)
    created_by_admin_id: Optional[int]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostGameSessions(BaseModel):
    player_id: int = Field(...)
    word_id: int = Field(...)
    date_played_dt: str = Field(..., max_length=100)
    guesses_data: Optional[str]=None
    game_status: str = Field(..., max_length=20)
    guess_count: Optional[int]=None
    share_token: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutGameSessionsId(BaseModel):
    id: str = Field(..., max_length=100)
    player_id: int = Field(...)
    word_id: int = Field(...)
    date_played_dt: str = Field(..., max_length=100)
    guesses_data: Optional[str]=None
    game_status: str = Field(..., max_length=20)
    guess_count: Optional[int]=None
    share_token: Optional[str]=None
    completed_at_dt: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutPlayersId(BaseModel):
    id: str = Field(..., max_length=100)
    user_id: int = Field(...)
    username: str = Field(..., max_length=50)
    avatar_url: Optional[str]=None
    current_streak: Optional[int]=None
    longest_streak: Optional[int]=None
    total_games_played: Optional[int]=None
    total_games_won: Optional[int]=None
    created_at_dt: Optional[str]=None
    updated_at_dt: Optional[str]=None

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



class PutFriendshipsId(BaseModel):
    id: str = Field(..., max_length=100)
    player_id: int = Field(...)
    friend_id: int = Field(...)
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetPlayersIdQueryParams(BaseModel):
    """Query parameter validation for get_players_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetFriendshipsIdQueryParams(BaseModel):
    """Query parameter validation for get_friendships_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetWordsIdQueryParams(BaseModel):
    """Query parameter validation for get_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteWordsIdQueryParams(BaseModel):
    """Query parameter validation for delete_words_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for get_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteGameSessionsIdQueryParams(BaseModel):
    """Query parameter validation for delete_game_sessions_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeletePlayersIdQueryParams(BaseModel):
    """Query parameter validation for delete_players_id"""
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


class DeleteFriendshipsIdQueryParams(BaseModel):
    """Query parameter validation for delete_friendships_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
