from openai import OpenAI
from dotenv import load_dotenv
import os

from tool_manager import execute_tool                   # This imports the execute_tool function from the tool_manager module

from tools import read_text_file                        # This imports the read_text_file function from the tools module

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
    
    text=user_input.lower()                                             # This converts the user input to lowercase for easier comparison

    if text.startswith("summarize "):                                   # This checks if the user input starts with "summarize " to trigger the summarization functionality

        file_name=user_input[10:].strip()
        file_content=read_text_file(
            "data/"+file_name
        )

        conversation.append(                                            # This appends the user sent messages into the conversation history
            {
                "role":"user",
                "content":f"Summarize the following document clearly {file_name}"
            }
            
        )

        if file_content is None:                                        # This checks if the file was not found and handles the error by notifying the user and appending the assistant's response to the conversation history

            print("\nAI Model: Sorry, the file was not found.")

            conversation.append(
                {
                    "role":"assistant",
                    "content":"Sorry, the file was not found."
                }
                
            )
            continue

        prompt=f"""Summarize the following document clearly     
                    {file_content}"""                                   # This creates a prompt for the AI model to summarize the content of the file

        response=client.chat.completions.create(
                model=os.getenv("MODEL"),
                messages=[
                
                        {
                            "role":"system",
                            "content":"You are a helpful assistant."
                        },
                
                        {
                            "role":"user",
                            "content":prompt
                        }
                
                        ]
            )

        ai_reply=response.choices[0].message.content                    # This retrieves the AI model's response from the API response object
        
        conversation.append(                                            # This appends the assistant's response in the conversation history
            {
                "role":"assistant",
                "content":ai_reply
            }
            
        )

        print("\nAI Model:", ai_reply)                                  # This prints the AI model's response to the console

        continue

    if text.startswith("explain "):                                     # Similar to the summarize functionality, this checks if the user input starts with "explain " to trigger the explanation functionality
    
            file_name=user_input[8:].strip()
            file_content=read_text_file(
                "data/"+file_name
            )
    
            conversation.append(
                {
                    "role":"user",
                    "content":f"Explain the following document clearly {file_name}"
                }
                
            )
    
            if file_content is None:
    
                print("\nAI Model: Sorry, the file was not found.")
    
                conversation.append(
                    {
                        "role":"assistant",
                        "content":"Sorry, the file was not found."
                    }
                    
                )
                continue
    
            prompt=f"""Explain the following document clearly 
                        {file_content}"""
    
            response=client.chat.completions.create(
                    model=os.getenv("MODEL"),
                    messages=[
                    
                            {
                                "role":"system",
                                "content":"You are a helpful assistant."
                            },
                    
                            {
                                "role":"user",
                                "content":prompt
                            }
                    
                            ]
                )
    
            ai_reply=response.choices[0].message.content
    
            
            conversation.append(
                {
                    "role":"assistant",
                    "content":ai_reply
                }
                
            )
    
            print("\nAI Model:", ai_reply)
    
            continue
    
    if text.startswith("ask"):                                     

                parts=user_input.split(maxsplit=2)                                 # This splits the user input into two parts: the command "ask" and the rest of the input, which is expected to be a file name
                
                #print(parts)                                                       # Just for debugging purposes, this line prints the parts of the user input after splitting

                file_name=parts[1].strip()   
                question=parts[2].strip()

                file_content=read_text_file(
                    "data/"+file_name
                )
        
                conversation.append(
                    {
                        "role":"user",
                        "content":f"Explain the following document clearly {file_name}"
                    }
                    
                )
        
                if file_content is None:
        
                    print("\nAI Model: Sorry, the file was not found.")
        
                    conversation.append(
                        {
                            "role":"assistant",
                            "content":"Sorry, the file was not found."
                        }
                        
                    )
                    continue
        
                prompt=f"""You are given a document.
                        Answer the user's question using only the information present in the document.
                        If the answer is not available, say "I couldn't find that information in the document."
                        Document:
                        {file_content}
                        Question:
                        {question}
                        """
        
                response=client.chat.completions.create(
                        model=os.getenv("MODEL"),
                        messages=[
                        
                                {
                                    "role":"system",
                                    "content":"You are a helpful assistant."
                                },
                        
                                {
                                    "role":"user",
                                    "content":prompt
                                }
                        
                                ]
                    )
        
                ai_reply=response.choices[0].message.content
        
                
                conversation.append(
                    {
                        "role":"assistant",
                        "content":ai_reply
                    }
                    
                )
        
                print("\nAI Model:", ai_reply)
        
                continue

    else:

        conversation.append(                                # If the user input does not start with "summarize " or "explain ", it is treated as a regular message and appended to the conversation history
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



        
