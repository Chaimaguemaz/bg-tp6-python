# slide 24, 26, 28
students = [
    (1000, "JOHN", "DOE", 14, 5),
    (2000, "BOB", "CARLTON", 7, 1),
    (3000, "RAYANE", "SMITH", 13, 3),
]


# slide 40, 41
def B(note: float) -> bool:
    return note >= 10  # slide 34


# slide 40, 41
def A(students: list) -> list:
    resultat = []  # slide 26
    for student in students:  # slide 38
        if B(student[3]):  # slide 28, 35
            result = "ADMIS"
        else:
            result = "AJOURNE"
        resultat.append({"mat": student[0], "result": result})  # slide 27, 31
    return resultat  # slide 32, 33


# slide 40
def C(students: list):
    for student in students:  # slide 38
        if B(student[3]):  # slide 35
            result = "ADMIS"
        else:
            result = "AJOURNE"
        print(f"{student[0]}: {result}")  # slide 55


# slide 55
if __name__ == "__main__":
    print(A(students))
    C(students)