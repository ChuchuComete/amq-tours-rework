from pydantic import BaseModel
from typing import List
from enum import Enum
import csv

def build_tourtype_enum(csv_path: str) -> type[Enum]:
    gamemodes = {}
    with open(csv_path, newline="", encoding="utf-8") as f:
        reader = csv.DictReader(f)
        for row in reader:
            name = row["Gamemode"]
            key = (name.upper().replace("+", "_PLUS_").replace("-", "_").replace(" ", "_"))
            gamemodes[key] = name
    return Enum("TourType", gamemodes, type=str)

TourType = build_tourtype_enum("gamemodes.csv")

class Player(BaseModel):
    name: str
    rating: float

class Players(BaseModel):
    players: List[Player]

class Team(BaseModel):
    player1: str
    player2: str

class WhiteList(BaseModel):
    teams: List[Team]


