from openai import OpenAI                                       # This imports the library which allow python to communicate withe the AI Model
from dotenv import load_dotenv                                  # Allows python to read values from the .env file
import os                                                       # This imports the python operating system packages

#load configuration from the .env file
load_dotenv()                                                   # This loads all the values from the .env file into our program

#Create a client that communicates with Ollama
client=OpenAI(                                                  # This helps to establish a connection to the AI Model
    base_url=os.getenv("BASE_URL"),
    api_key=os.getenv("API_KEY")
)

#Send a question to the AI model
response=client.chat.completions.create(                        # This is the functions which is used when the user sends the question to the AI Model and the reply we get back from the AI Model is stored inside the variable called response
    model=os.getenv("MODEL"),
    messages=[
        {
            "role":"user",                                      # This tells the AI Model who is trying to access the AI Model  - follows Key model
            "content":"Write a small poem about love with rhyming of words at end of each line"        # This tells the question which is asked to the AI Model        - follows Value model
        }
    ])

#Display the response  
print(response.choices[0].message.content)                      # This function returns a large response object containing various information. Tha actual answer is stored in [0]. This just extracts the text and prints it on the screen.