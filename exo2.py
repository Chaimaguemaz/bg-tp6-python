import json  # slide 33, 49

# slide 31, 32
C = [
    {"nom": "compte1", "solde": 1000},
    {"nom": "compte2", "solde": 500},
    {"nom": "compte3", "solde": 3000},
]


# slide 40, 41
def deposer(c: dict, somme: float) -> str:
    if somme > 0:  # slide 35
        c["solde"] += somme  # slide 34, 40
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})  # slide 33


# slide 40, 41
def retirer(c: dict, somme: float) -> str:
    if somme > 0 and somme <= c["solde"]:  # slide 34, 35
        c["solde"] -= somme  # slide 34
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})  # slide 33


# slide 40, 41
def afficher(c: list) -> str:
    total = 0  # slide 43
    for compte in c:  # slide 38
        total += compte["solde"]  # slide 31
    return json.dumps({"total": total})  # slide 33


# slide 40, 41
def filtre1000(c: list) -> str:
    # slide 39
    resultat = [
        {"compte": compte["nom"], "solde": compte["solde"]}
        for compte in c
        if compte["solde"] >= 1000
    ]
    return json.dumps(resultat)  # slide 33


# slide 40, 41
def trier(c: list) -> str:
    comptes_tries = sorted(c, key=lambda compte: compte["solde"], reverse=True)  # slide 42
    resultat = [{"compte": x["nom"], "solde": x["solde"]} for x in comptes_tries]  # slide 39
    return json.dumps(resultat)  # slide 33


# slide 55
if __name__ == "__main__":
    print(deposer(C[0], 200))  # slide 32
    print(retirer(C[1], 100))
    print(retirer(C[1], 5000))
    print(deposer(C[2], -50))
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))