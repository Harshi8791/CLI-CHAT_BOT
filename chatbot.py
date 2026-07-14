from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from dotenv import load_dotenv
import os

# Load environment variables
load_dotenv()

# Model init (ek hi baar)
llm = ChatGroq(
    model="llama-3.3-70b-versatile",
    temperature=0,
    api_key=os.getenv("GROQ_API_KEY")
)

# Prompt template (correct way)
prompt = ChatPromptTemplate.from_messages([
    ("system", "You are a smart helpful assistant."),
    ("user", "{content}")
])

his=[]
chain = prompt | llm

# CLI loop
print("Chatbot started! Type 'quit' to exit.\n")
while True:
    userinput = input("You: ")
    his.append(userinput)
    if userinput.lower() == "quit":
        print("Chatbot stopped.")
        break
    
    res = chain.invoke({"content": his})
    print("AI:", res.content)
    his.append(res.content)
