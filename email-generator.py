# Day 1 - Session 2: AI Email Generator
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

llm = ChatOllama(model="llama3.2", temperature=0.7)

prompt = ChatPromptTemplate.from_messages([
    ("system", """You are a professional email writer. 
    Write clear, concise emails appropriate for the given tone.
    Format with Subject, greeting, body, and sign-off."""),
    ("human", """
    Write an email with the following details:
    - Tone: {tone}
    - From: {sender}
    - To: {recipient}
    - Purpose: {purpose}
    - Key points to include: {key_points}
    """)
])

chain = prompt | llm | StrOutputParser()

# Interactive email generator
print("AI Email Generator")
print("=" * 40)

tone = input("Tone (formal/casual/persuasive/apologetic): ")
sender = input("Your name: ")
recipient = input("Recipient (e.g., 'HR Manager at Google'): ")
purpose = input("Purpose of email: ")
key_points = input("Key points to include (comma separated): ")

print("\nGenerating email...\n")
print("=" * 40)

result = chain.invoke({
    "tone": tone,
    "sender": sender,
    "recipient": recipient,
    "purpose": purpose,
    "key_points": key_points
})

print(result)