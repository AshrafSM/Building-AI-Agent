from openai import OpenAI
from dotenv import load_dotenv
import os

load_dotenv()

client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("Welcome to the AI Model Chatbot!")
print("="*40)

conversation=[]                                         # This stores the conversation history

while True:
    user_input = input("\nYou: ")

    conversation.append(                                # This appends the user sent messages into the conversation history
        {
            "role":"user",
            "content":user_input
        }
    )

    if user_input.lower()=="quit":
        print("Exiting the chatbot, Goodbye!")
        break

    if user_input.lower()=="history":

        print("\n","="*40)
        print("Showing Conversation History")
        print("="*40)

        for message in conversation:
            print(f"{message['role'].title()} : {message['content']}")

        print("="*40)
        break

    response=client.chat.completions.create(
        model=os.getenv("MODEL"),
        messages=conversation                           # Here we are sharing the entire conversation
    )

    ai_reply=response.choices[0].message.content

    print("\nAI Model: ", ai_reply)

    conversation.append(                                # Here we are appending the assistant's response in the conversation 
        {
            "role":"assistant",
            "content":ai_reply
        }
    )

        