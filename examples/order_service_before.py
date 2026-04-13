# Messy module: no docs, unclear responsibilities, magic numbers.


def go(d):
    t = 0
    for i in d["items"]:
        if i["type"] == 1:
            t += i["q"] * 9.99
        elif i["type"] == 2:
            t += i["q"] * 4.5
        else:
            t += i["q"] * 1.0
    if d.get("vip"):
        t = t * 0.85
    if d.get("country") == "DE":
        t = t * 1.19
    return round(t, 2)
