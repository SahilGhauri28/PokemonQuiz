def pokemon_questions():
    squirtle = 0
    charmander = 0
    bulbasaur = 0

    questions = [
        ["Which one is your favourite activity out of these options?",
         "A. Flying", "B. Swimming", "C. Hiking"],

        ["Which of these best describes you?",
         "A. Courageous", "B. Shy", "C. Spontaneous"],

        ["Where would you rather be right now?",
         "A. Amazon Rainforest", "B. Hawaii", "C. Antarctica"]
    ]

    for question in questions:
        print(question[0])
        print(question[1])
        print(question[2])
        print(question[3])

        while True:
            answer = input("Choose A, B or C: ")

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
                print("Please enter a valid answer")

    return bulbasaur, charmander, squirtle


def choose_pokemon(bulbasaur, charmander, squirtle):

    if bulbasaur >= charmander and bulbasaur >= squirtle:
        return "Bulbasaur"

    elif charmander >= bulbasaur and charmander >= squirtle:
        return "Charmander"

    else:
        return "Squirtle"


def main():
    print("This is the Pokemon starter quiz! Which starter will you get?")

    name = input("What is your name? ")

    print("Answer 3 questions!")

    bulbasaur, charmander, squirtle = pokemon_questions()

    pokemon = choose_pokemon(bulbasaur, charmander, squirtle)
    print("Congratulations", name)
    print("Your starter Pokemon is", pokemon)

    print("Your scores:")
    print("Bulbasaur:", bulbasaur)
    print("Charmander:", charmander)
    print("Squirtle:", squirtle)


main()
