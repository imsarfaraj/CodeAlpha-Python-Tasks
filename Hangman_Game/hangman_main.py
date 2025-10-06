import random


class Hangman_Game:
    def __init__(self, lst):
        self.lst = lst

    def show(self):
        try:
            select_word = list(random.choice(self.lst))
            new_list = ['_' for _ in select_word]

            revealed_index = set()
            chances = 6
            print("Word to guess:", " ".join(new_list))

            while chances > 0 and "_" in new_list:
                c = input("Enter any letter: ").lower()

                # Exception for invalid input
                if not c.isalpha() or len(c) != 1:
                    print("Please enter a single alphabetic character.")
                    continue

                found = False
                for i, char in enumerate(select_word):
                    if char == c and i not in revealed_index:
                        new_list[i] = c
                        revealed_index.add(i)
                        found = True

                if not found:
                    chances -= 1
                    print(f"Wrong guess! Chances left: {chances}")

                print(" ".join(new_list))

            if "_" not in new_list:
                print("Congratulations! You guessed the word:", "".join(select_word))
            else:
                print("Out of chances! The word was:", "".join(select_word))

        except Exception as e:
            print("An unexpected error occurred:", e)


word_list = ['apple', 'banana', 'orange', 'mango', 'grapes']

if __name__ == "__main__":
    while True:
        try:
            start = input("\nDo you want to start the game? (yes/no): ").lower()
            if start == 'yes':
                hg_obj = Hangman_Game(word_list)
                hg_obj.show()
                again = input("\nDo you want to play again? (yes/no): ").lower()
                if again != 'yes':
                    print("Thanks for playing!")
                    break
            else:
                print("Goodbye!")
                break
        except KeyboardInterrupt:
            print("\nGame interrupted by user. Goodbye!")
            break
        except Exception as e:
            print("An error occurred:", e)
