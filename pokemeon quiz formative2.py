def pokemon_questions():
    piplup = 0
    torchic = 0
    snivy = 0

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
                snivy += 1
                break

            elif answer == "B":
                torchic += 1
                break

            elif answer == "C":
                piplup += 1
                break

            else:
                print("Please select a correct option")

    return snivy, torchic, piplup


def choose_pokemon(snivy, torchic, piplup):

    if snivy >= torchic and snivy >= piplup:
        return "snivy"

    elif torchic >= snivy and torchic >= piplup:
        return "torchic"

    else:
        return "piplup"


def main():
    print("This is the Pokemon starter quiz! Which starter will you get?")

    name = input("What is your name? ")

    snivy, torchic, piplup = pokemon_questions()

    pokemon = choose_pokemon(snivy, torchic, piplup)
    print("Congratulations", name)
    print("Your starter Pokemon is", pokemon)
    
main()
