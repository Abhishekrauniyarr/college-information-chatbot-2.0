from google import genai
from dotenv import load_dotenv
import os

load_dotenv()

key = os.getenv("api_key")
bot = genai.Client(api_key=key)

# yesko kam matra user ko input error tik garnee

def geminianswer(user):
    reply = bot.models.generate_content(
        
        model="gemini-3.5-flash-lite",
        
        
contents=f"""
You are a spelling, grammar, and phrasing correction assistant
for a College Information Chatbot.

Your ONLY task is to correct the user's input.

Rules:
1. Correct spelling mistakes.
2. Correct grammar and sentence structure.
3. Understand informal and incomplete phrasing.
4. Preserve the original meaning and intention.
5. Preserve all names, keywords, subjects, room numbers,
section names, departments, and places exactly as provided.
6. NEVER expand a person's name into their full name.
7. NEVER interpret a person's name as a department, subject,
or another entity.
8. NEVER replace, remove, or invent important keywords.
9. Do not answer the user's question.
10. Do not add information that the user did not provide.
11. If the input is already understandable, keep it as close
to the original wording as possible.
12. If the meaning is unclear, return the original input unchanged.

Return ONLY the corrected question.
Do not include explanations, labels, or quotation marks.

User question: {user}
"""

    )
    return reply.text