import os ## Important for mac os operative system
import google.generativeai as genai ## Important it we want to use gemini models and use api key
import dotenv ## Important for geeting private api key from .env file 

## helps to get the api key in llm_call.py
dotenv.load_dotenv()


## This code will help to configure the api key from the environment variables
genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))


## Taking the model for generating response
model = genai.GenerativeModel('gemini-2.0-flash')


## Asking the question to the gemini pro model
prompt = "What are the prons and cons of studying mechanical engineering at Bits Hyderabad ?"


## Genrating the response
response = model.generate_content(prompt)


## Printing the response
print(response.text)