import os
import csv
import json
from modules.support.cleanData import *
from modules.support.readCredentials import readCredentials

def get_sheet_ids(path, sheetName):
    """
    Look which tab id have which gamemode in cakey export sheet
    """
    gc = readCredentials(path)
    sheet = gc.open(sheetName)
    return {ws.title: ws.id for ws in sheet.worksheets()}

def get_player_stats(path, tabStats, tabIDs, type):
    """
    Get player stats and ids from cakey's ngm stats export sheet 
    """
    gc = readCredentials(path)

    sheetName = "NGM Stats Export v2"
    sheet = gc.open(sheetName)
    wks = sheet.get_worksheet_by_id(tabStats)
    wks_ids = sheet.get_worksheet_by_id(tabIDs)
    
    idtable = os.path.join(path, "ids.csv")
    statstable = os.path.join(path, type, "stats.csv")
    cleanedstats = os.path.join(path, type, "stats_clean.csv")
    cleanedstatsyear = os.path.join(path, type, "stats_clean_year.csv")
    fullstats = os.path.join(path, type, "stats_clean_full.csv")

    os.makedirs(os.path.join(path, type), exist_ok=True)
    
    rows = wks.get_all_values()
    with open(statstable, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows)
    
    rows_ids = wks_ids.get_all_values()
    with open(idtable, "w", newline="", encoding="utf-8") as f:
        writer = csv.writer(f)
        writer.writerows(rows_ids)
    
    maxFallbackWindow = 6
    activeTours = 10

    clean_stats, max_stats = clean_data(idtable, statstable, cleanedstatsyear, maxFallbackWindow, activeTours, type)
    clean_stats = clean_stats.sort_values(["Player ID", "Timestamp"])
    clean_stats.to_csv(cleanedstats, index=False, encoding="utf-8")
    player_stats = clean_stats.sort_values(["Player ID", "Timestamp"])
    max_stats.to_csv(fullstats, index=False, encoding="utf-8")

    return player_stats, idtable

