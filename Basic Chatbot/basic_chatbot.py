class Basic_ChatBot:
    def __init__(self):
        pass

    def working_fun(self, user_text):
        try:
            text = user_text.lower().strip()

            if text == 'Hello'.lower():
                print('Hi')
            elif text == 'how are you'.lower():
                print("I'm fine, thanks!")
            elif text == 'bye'.lower():
                print("Goodbye!")
            else:
                print("What are you saying i don't understand, Sorry!")

        except Exception as e:
            print(f"Error occurred: {e}")

def main():
    try:
        chatbot = Basic_ChatBot()

        while True:
            text = input("Chat with Bot: ").strip()
            if not text:
                print("Please Enter valid input")
                continue

            chatbot.working_fun(text)

            if text.lower() == 'bye':
                break
    except KeyboardInterrupt:
        print("\nChat interrupted by user. Goodbye!")
    except Exception as e:
        print(f"Error occured: {e}")

if __name__ == '__main__':
    main()




