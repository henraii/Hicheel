BOT_NAME = "God bot"


def bot_s22c067b(my_history, opp_history, rnd):
    n = len(opp_history)
    if n == 0:
        return "C"
    if n >= 10:
        k = min(n, 20)
        bad = sum(opp_history[i] == "D" and my_history[i - 1] == "C" for i in range(1, k))
        if bad >= 3:
            return "D"
    if n >= 2 and opp_history[-2:] == ["C", "D"] and my_history[-2:] == ["D", "C"]:
        return "C"
    if n >= 3 and opp_history[-3:] == ["D", "D", "D"] and my_history[-3:] == ["D", "D", "D"] and "C" in opp_history:
        return "C"
    return opp_history[-1]
