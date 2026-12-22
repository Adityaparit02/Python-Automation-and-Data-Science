from ollama import chat

messages = [
    {
    "role": "system", 
    "content": "You are a Python programming teacher"
    }
]

print("Marvellous Python Tutor")
print("Type exit to stop")

while True:
    #Accept User Input
    print("-"*40)
    question = input("\nYou : ").strip()

    #stop chatbot
    if question.lower() == "exit":
        print("Thank you for using Marvellous Bot")
        break

    #ignore Empty line
    if not question:
        continue

    messages.append(
        {
            "role" : "user",
            "content" : question
        }
    )

    Response = chat(
        model = "llama3.2:1b",
        messages=messages
    )

    answer = Response.message.content

    print("\nMarvellous AI : ", answer)

    messages.append
    (
        {
            "role" : "assistant",
        "content" : answer
        }
    )