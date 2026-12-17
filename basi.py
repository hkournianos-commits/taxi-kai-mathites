# 1. Ta mathimata
mathimata = {
    "1": {"name": "Mathimatika"},
    "2": {"name": "Xhmeia"},
    "3": {"name": "Arxaia"},
}

# 2. Oi daskaloi (o kathenas didaskei ena mathima)
daskaloi = {
    "1": {"name": "Giorgos", "surname": "Greek", "id_mathimatos": "1" , "misthos": 1200 },
    "2": {"name": "Hlias", "surname": "Kourni", "id_mathimatos": "2", "misthos": 1350},
    "3": {"name": "Manos", "surname": "Nikol", "id_mathimatos": "3", "misthos": 1250},
}

# 3. Oi mathites (adeio sthn arxi)
mathites = {
    "1": {"name": "Giorgos", "surname": "Xristou", "id_mathimatos": "1" ,"ilikia": 22},
    "2": {"name": "Marios", "surname": "Georgopoulos", "id_mathimatos": "1", "ilikia": 25},
    "3": {"name": "Xristina", "surname": "Mpiliou", "id_mathimatos": "3", "ilikia": 20},
}

# 4. H vasi pou ta exei ola mazi
basi = {
    "mathimata": mathimata,
    "daskaloi": daskaloi,
    "mathites": mathites,
}


def get_mathites():
    return basi["mathites"].values()


def get_daskaloi():
    return basi["daskaloi"].values()


def get_mathimata():
    return basi["mathimata"].values()