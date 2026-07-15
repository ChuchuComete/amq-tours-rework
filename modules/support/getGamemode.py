import pandas as pd

def get_gamemode_infos(path, gamemode):
    df = pd.read_csv(path)
    row = df[df["Gamemode"].str.lower() == gamemode.lower()]
    if row.empty:
        return f"No entry found for gamemode '{gamemode}'"
    
    row = row.iloc[0]
    result = {
        "code": int(row["Code"]),
        "tabstats_id": int(row["tabStats ID"]),
        "distribution_guesses": {
            int(col): (float(row[col]) if isinstance(row[col], float) else int(row[col]))
            for col in ["1", "2", "3", "4", "5"]
            if not pd.isna(row[col])
        }
    }
    return result