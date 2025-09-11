import os
from pypdf import PdfReader
import google.generativeai as genai
import dotenv

dotenv.load_dotenv()

## Manually extracting information using PDfREADER
pdf_file = "/Users/rohit/agentic-ai-project/Agentic_Challenge/agentic_ai_project/agentic-ai-project/level 1/Level 1/Document.pdf"

reader = PdfReader(pdf_file)

text = ""
for page in reader.pages:
    text += page.extract_text() + "\n"

## Using Google Generative AI

genai.configure(api_key=os.getenv("GOOGLE_API_KEY"))

model = genai.GenerativeModel('gemini-2.0-flash')

prompt = "Provide a short summary of the folloeing text:\n\n"

analyse_content = model.generate_content(prompt + text)

print(analyse_content.text)



