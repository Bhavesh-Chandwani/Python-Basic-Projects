from openai import OpenAI

key = "Your OPENAI API KEY"

client = OpenAI(
    api_key=key
)
def chat_with_opeanai(client, messages):
    response = client.chat.completions.create(
        model="gpt-4o",
        messages=messages,
    )
    return response.choices[0].message.content

def main():
    messages = [
        {"role" : "system", "content" : "You are a helpful Assistant."}
    ]
    print("Ask anything! Type exit to quit")
    while True:
        user_input = input("You: ")
        if user_input.lower() == "exit":
            break
        messages.append({"role" : "user", "content" : user_input})

        reply = chat_with_opeanai(client, messages)
        print("Bot: ", reply)
        messages.append({"role" : "assisstant" , "content" : reply})

if __name__ == "__main__":
    main()