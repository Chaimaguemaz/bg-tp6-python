students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


def B(note: float) -> bool:
    return note >= 10


def A(students: list) -> list:
    resultats = []
    for etudiant in students:
        mat = etudiant[0]
        note = etudiant[3]
        if B(note):
            decision = "ADMIS"
        else:
            decision = "AJOURNE"
        resultats.append({"mat": mat, "result": decision})
    return resultats


def C(students: list):
    for etudiant in students:
        mat = etudiant[0]
        note = etudiant[3]
        if B(note):
            print(str(mat) + ": ADMIS")
        else:
            print(str(mat) + ": AJOURNE")


if __name__ == "__main__":
    print(A(students))
    C(students)