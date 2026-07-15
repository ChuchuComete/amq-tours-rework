# PREREQUISITES

Install python, you will need it for all the tools

# Download the necessary tools

- Download the .zip as seen by image
- Extract it
- (ONE TIME ONLY) Run the provided `setup.bat` file, or you can `pip install -r config\requirements.txt` if you can use the command line
- Download the credentials folder from Discord and put the folder inside the `AMQTours` folder
- You can now host tours, more instructions on each file and its usage in the respective folder readme

# Folder Structure

AMQ new repo/
├── config/
│   ├── blacklist.csv
│   ├── gamemodes.csv
│   ├── requirements.txt
│   └── setup.command
├── credentials/
│   ├── authorized_user.json
│   └── credentials.json
├── data/
│   ├── Random/
│   │   ├── stats_clean_full.csv
│   │   ├── stats_clean_year.csv
│   │   ├── stats_clean.csv
│   │   └── stats.csv
│   ├── Watched/
│   │   ├── stats_clean_full.csv
│   │   ├── stats_clean_year.csv
│   │   ├── stats_clean.csv
│   │   └── stats.csv
│   └── ids.csv
├── modules/
│   ├── support/
│   │   ├── __init__.py
│   │   ├── changelogMVPs.py
│   │   ├── cleanData.py
│   │   ├── computeRanks.py
│   │   ├── generateCodes.py
│   │   ├── getAliases.py
│   │   ├── GetBlacklist.py
│   │   ├── getGamemode.py
│   │   ├── getGuess.py
│   │   ├── GetPlayerStats.py
│   │   ├── getRanks.py
│   │   ├── getTourlist.py
│   │   ├── handleCodes.py
│   │   ├── LPProblem.py
│   │   ├── readCredentials.py
│   │   ├── reset.py
│   │   ├── saveElos.py
│   │   └── trim.py
│   └── __init__.py
├── .gitignore
├── backend.py
├── models.py
├── README.md
└── setup.bat


## Backend

API with all the main tools to host a tour (solver)

`uvicorn backend:app --reload` to run backend.

### Solver

Create balanced teams

Used modules : 
- GetPlayerStats to get people stats in the data folder
- GetGamemode to get gamemode infos (codes, stats, guesses distribution)
- GetBlacklist to get blacklist
- LPProblem to make balanced teams
- getGuess to calculate guesses for every player based on stats available on data folder
- handleCodes to display teams + total + guesses + avg elo of whole tour
