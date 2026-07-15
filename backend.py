from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from modules.support.LPProblem import LPProblem
from modules.support.handleCodes import handleCodes
from modules.support.getGamemode import get_gamemode_infos
from modules.support.GetBlacklist import get_blacklist
from modules.support.GetPlayerStats import get_player_stats, get_sheet_ids
from models import Players, WhiteList, TourType
from typing import Optional

print(get_sheet_ids("data", "NGM Stats Export v2"))

app = FastAPI()

origins = ["http://127.0.0.1:5000", "http://localhost:5000"]
app.add_middleware(CORSMiddleware, allow_origins=origins, allow_credentials=True, allow_methods=["*"], allow_headers=["*"])

@app.post("/solver")
def solver(people: Players, team_size: int, tourType: TourType, whitelist: Optional[WhiteList], separateT1: bool):
    """
    Create balanced teams for any mode available in config/gamemodes.csv
    """

    idtable = 1903970832
    blacklist_path = "config/blacklist.csv"
    gamemodes_path = "config/gamemodes.csv"
    stats_folder = "data"

    
    players = [(p.name, p.rating) for p in people.players]
    whitelist = [[team.player1, team.player2] for team in whitelist.teams]
    p_values = {p.name: p.rating for p in people.players}
    teams_number = int(len(players) / team_size)
    blacklist = get_blacklist(blacklist_path)
    
    # Get teams
    solution = LPProblem(players, team_size, blacklist, whitelist, max_solutions=1, think_time=15000, separateT1=separateT1)[0]

     # Get gamemodes infos (codes, guesses distribution, stats)
    gamemode_infos = get_gamemode_infos(gamemodes_path, tourType)
    guesses_distribution = gamemode_infos["distribution_guesses"]
    codes = gamemode_infos["code"]
    tabstats_ids = gamemode_infos["tabstats_id"]

    # Get latest stats/ids sheets
    player_stats, idtable = get_player_stats(stats_folder, tabstats_ids, idtable, tourType)
    
    return handleCodes(foundSolutions=[solution], p_values=p_values, k=teams_number, player_stats=player_stats, idtable=idtable, guesses_distribution=guesses_distribution, codes=codes)

#uvicorn backend:app --reload