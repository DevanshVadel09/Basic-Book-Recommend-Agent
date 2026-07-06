from model.chain import get_chain


def main():

    # load BookGPT pipeline
    chain = get_chain()


    print("""
=========================
        BookGPT
=========================

Type 'exit' to stop

""")


    while True:

        user_input = input("You: ")


        if user_input.lower() == "exit":
            print("Closing BookGPT...")
            break


        response = chain.invoke(
            {
                "question": user_input
            }
        )


        print(
            "\nBookGPT:",
            response.content,
            "\n"
        )



if __name__ == "__main__":
    main()