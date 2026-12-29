from openai import OpenAI
from dotenv import load_dotenv
import os

from tools import (
    get_current_time,
    roll_dice,
    generate_password
)

from tool_manager import execute_tool

load_dotenv()

client=OpenAI(
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

print("="*40)
print("Welcome to the AI Model Chatbot!")
print("="*40)


roles = {                                               # This defines the different roles that the AI can take on based on user choice
 
    "1": "You are a friendly school teacher. Explain every concept using simple language and real-life examples.",

    "2": "You are a senior Python developer. Explain programming concepts clearly and always include Python examples.",

    "3": "You are an experienced travel guide. Recommend places, food, transportation and travel tips.",

    "4": "You are a motivational coach. Encourage the user and give practical advice with a positive attitude.",

    "5": "You are a professional interviewer. Ask one interview question at a time and provide feedback after each answer."
}

print("\nChoose Your Assistant\n")

print("1. Teacher")
print("2. Python Expert")
print("3. Travel Guide")
print("4. Motivational Coach")
print("5. Interviewer")

choice = input("\nEnter your choice : ")

conversation = [
    {
        "role": "system",
        "content": roles.get(
            choice,
            "You are a helpful AI assistant."
        )
    }
]                                        

while True:
    user_input = input("\nYou: ")

    if user_input.lower()=="quit":
        print("Exiting the chatbot, Goodbye!")
        break

    if user_input.lower()=="history":

        print("="*40)
        print("Showing Conversation History")
        print("="*40)

        for message in conversation:
            print(f"{message['role'].title()} : {message['content']}")

        print("="*40)
        continue

    conversation.append(                                # This appends the user sent messages into the conversation history
        {
            "role":"user",
            "content":user_input
        }
    )

    tool_result=execute_tool(user_input)

    if tool_result:

        print("\nAI Model: ", tool_result)
        conversation.append(                                # Here we are appending the assistant's response in the conversation 
                {
                    "role":"assistant",
                    "content":tool_result
                }
            )
        continue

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



        