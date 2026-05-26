def add_user(users):
    name = input("Podaj imię użytkownika: ")
    age = int(input("Podaj wiek użytkownika: "))
    score = int(input("Podaj wynik testu AI: "))

    new_user = {
        "name": name,
        "age": age,
        "score": score
    }

    users.append(new_user)
    print("Dodano użytkownika.\n")


def show_users(users):
    if len(users) == 0:
        print("Brak użytkowników.\n")
    else:
        print("Lista użytkowników:")

        for person in users:
            print(
                person["name"],
                "| wiek:",
                person["age"],
                "| wynik:",
                person["score"]
            )

        print()


def show_average_score(users):
    if len(users) == 0:
        print("Nie można obliczyć średniej.\n")
    else:
        score_sum = 0

        for person in users:
            score_sum += person["score"]

        average_score = score_sum / len(users)

        print("Średni wynik użytkowników:", average_score)
        print()


def show_best_user(users):
    if len(users) == 0:
        print("Brak użytkowników.\n")
    else:
        best = users[0]

        for person in users:
            if person["score"] > best["score"]:
                best = person

        print(
            "Najlepszy użytkownik:",
            best["name"],
            "| wynik:",
            best["score"]
        )
        print()


users = []

while True:
    print("===== MENU =====")
    print("1. Dodaj użytkownika")
    print("2. Wyświetl użytkowników")
    print("3. Pokaż średni wynik")
    print("4. Pokaż najlepszego użytkownika")
    print("5. Zakończ program")

    option = input("Wybierz opcję: ")

    if option == "1":
        add_user(users)

    elif option == "2":
        show_users(users)

    elif option == "3":
        show_average_score(users)

    elif option == "4":
        show_best_user(users)

    elif option == "5":
        print("Program został zakończony.")
        break

    else:
        print("Wybrano nieprawidłową opcję.\n")