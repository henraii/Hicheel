BOT_NAME = "Тэвчээртэй шүүгч"


def bot_s22c067b(my_history, opp_history, rnd):
    n = len(opp_history)
    if n == 0:
        return "C"
    if n >= 10:
        k = min(n, 20)
        bad = sum(opp_history[i] == "D" and my_history[i - 1] == "C" for i in range(1, k))
        if bad >= 3:
            return "D"
    return opp_history[-1]
