def fukuri(ganpon, nennri, nensu):
    zandaka = ganpon * 1000
    for i in range(nensu):
        zandaka += zandaka * nennri
    return int(zandaka)


def tanri(ganpon, nenri, nensu):
    zandaka = ganpon * 1000
    for i in range(nensu):
        zandaka += ganpon * 1000 * nenri
    return int(zandaka)


def hikaku(ganpon, nennri, nensu):
    print(f"元本: {ganpon}万円, 年利: {nennri * 100}%, 年数: {nensu}年で預けた場合")
    fu = fukuri(ganpon, nennri, nensu) / 1000
    ta = tanri(ganpon, nennri, nensu) / 1000
    print(f"福利の棒が{fu-ta:.1f}円多く受け取れます")


def hituyou_nensu(ganpon, nennri, uketori):
    print(f"年利{nennri:.0%}で利子を{uketori}円受け取るためには")
    kaku_f = 0
    year_t = 0
    while kaku_f < uketori:
        kaku_f = fukuri(ganpon, nennri, year_t) - ganpon * 1000
        year_t += 1
    print(f"元本{ganpon}万円を{year_t}年預ける必要があります")


hikaku(100, 0.05, 10)
hituyou_nensu(100, 0.05, 300)
