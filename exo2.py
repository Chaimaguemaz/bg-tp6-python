import json

C = [
    {"nom": "compte1", "solde": 3000.0},
    {"nom": "compte2", "solde": 500.0},
    {"nom": "compte3", "solde": 1000.0},
]


def deposer(c: dict, somme: float) -> str:
    if somme <= 0:
        raise ValueError("Montant invalide")
    c["solde"] += somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def retirer(c: dict, somme: float) -> str:
    if somme <= 0:
        raise ValueError("Montant invalide")
    if somme > c["solde"]:
        raise ValueError("Solde insuffisant")
    c["solde"] -= somme
    return json.dumps({"compte": c["nom"], "solde": c["solde"]})


def afficher(c: list) -> str:
    total = sum(x["solde"] for x in c)
    return json.dumps({"total": total})


def filtre1000(c: list) -> str:
    res = [{"compte": x["nom"], "solde": x["solde"]} for x in c if x["solde"] >= 1000]
    return json.dumps(res)


def trier(c: list) -> str:
    res = sorted(c, key=lambda x: x["solde"], reverse=True)
    return json.dumps([{"compte": x["nom"], "solde": x["solde"]} for x in res])


if __name__ == "__main__":
    print(deposer(C[0], 200))
    print(retirer(C[1], 100))
    print(afficher(C))
    print(filtre1000(C))
    print(trier(C))
    