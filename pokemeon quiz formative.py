

def ask_questions():

    bulbasaur = 0
    charmander = 0
    squirtle = 0

    questions = [
        ["What is your favourite activity?",
         "A. Relaxing", "B. Exploring", "C. Swimming"],

        ["How would your friends describe you?",
         "A. Calm", "B. Brave", "C. Funny"],

        ["Where would you rather go?",
         "A. Forest", "B. Mountain", "C. Beach"]
    ]

    for question in questions:

        print(question[0])
        print(question[1])
        print(question[2])
        print(question[3])

        while True:
            answer = input("Choose A, B or C: ").strip().upper()

            if answer == "A":
                bulbasaur += 1
                break

            elif answer == "B":
                charmander += 1
                break

            elif answer == "C":
                squirtle += 1
                break

            else:
                print("Invalid answer. Try again.")

    return bulbasaur, charmander, squirtle


def choose_pokemon(bulbasaur, charmander, squirtle):

    if bulbasaur >= charmander and bulbasaur >= squirtle:
        return "Bulbasaur"

    elif charmander >= bulbasaur and charmander >= squirtle:
        return "Charmander"

    else:
        return "Squirtle"


def main():

    print("Welcome to the Pokemon Starter Quiz!")

    name = input("What is your name? ")

    print("Answer 3 questions to find your starter Pokemon!")

    bulbasaur, charmander, squirtle = ask_questions()

    pokemon = choose_pokemon(bulbasaur, charmander, squirtle)


    print("Congratulations", name + "!")
    print("Your starter Pokemon is", pokemon + "!")

    print("Your scores:")
    print("Bulbasaur:", bulbasaur)
    print("Charmander:", charmander)
    print("Squirtle:", squirtle)


main()
