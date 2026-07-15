import pandas as pd

def guess_gr(thresholds, avg_gr):
    if avg_gr:
        for threshold, result in thresholds:
            if avg_gr >= threshold:
                return result
    return "x"

def format_ranges(guesses_distribution: dict):
    sorted_items = sorted(guesses_distribution.items(), reverse=True)
    ranges = ""
    for i, (guess, threshold) in enumerate(sorted_items):
        if i == 0:
            text = f"≥{threshold}%"
        else:
            prev_threshold = sorted_items[i-1][1]
            text = f"{threshold}% - {prev_threshold}%"
        ranges += f"{text}: {guess}\n"

    min_guess, min_threshold = sorted_items[-1]
    ranges += f"<{min_threshold}%: {min_guess - 1}\n"
    return ranges

def get_guess(name, player_stats, idtable, guesses_distribution):
    try:
        alias_df = pd.read_csv(idtable)
        alias_df["Player Name"] = alias_df["Player Name"].str.strip().str.lower()
        player_id = alias_df.loc[alias_df["Player Name"] == name, 'Player ID'].iloc[0]
        avg_gr = player_stats.loc[player_stats["Player ID"] == player_id, "Guess rate"].mean()
        if pd.isna(avg_gr):
            avg_gr = None
    except IndexError:
        avg_gr = None
    
    thresholds = [(value, str(key)) for key, value in sorted(guesses_distribution.items(), reverse=True)]
    thresholds.append((-float('inf'), str(min(guesses_distribution))))
    return guess_gr(thresholds, avg_gr)