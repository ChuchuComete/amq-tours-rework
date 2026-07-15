from modules.support.getGuess import get_guess, format_ranges

def handleCodes(
        foundSolutions,
        p_values,
        k,
        player_stats=None,
        idtable=None,
        guesses_distribution=None,
        codes=None
        ):
    
    txtvar = ""

    for idx, sol in enumerate(foundSolutions, 1):
        team_map = [[] for _ in range(k)]
        for name, p in sol.items():
            team_map[p].append((name, p_values[name]))
        avg = 0
        for i, team in enumerate(team_map):
            members = " ".join(f"{n} ({v:.3f})" for n, v in sorted(team, key=lambda x: x[1], reverse=True))
            guess_str = "".join(get_guess(name, player_stats, idtable, guesses_distribution) for name, _ in sorted(team, key=lambda x: x[1], reverse=True))
            total = sum(v for _, v in team)
            team_msg = f"{members} | Total = {total:.3f} | Guesses = [{guess_str}]\n"
            print(team_msg)
            txtvar += team_msg
            avg += round(total, 4)
        txtvar += "\n"
        print()

    txtvar += f"Average: {round(avg / k, 4)}\n"
    txtvar += "\n<YOURCHALLONGEURLHERE>\n"

    if codes:
        txtvar += f"```{codes}```\n"

    if guesses_distribution:
        txtvar += "Distribution of guesses:\n"
        txtvar += str(format_ranges(guesses_distribution))

    return txtvar