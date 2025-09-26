from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_core.messages import HumanMessage
import os
from dotenv import load_dotenv
import getpass
from search import search

load_dotenv()

# Ensure API key is set
if not os.environ.get("GOOGLE_API_KEY"):
    os.environ["GOOGLE_API_KEY"] = getpass.getpass("Enter API key for Google Gemini: ")

# LLM initialization
llm = ChatGoogleGenerativeAI(
    model="gemini-2.5-flash",
    temperature=0.3
)

def answer_question(question: str) -> str:
    # Step 1: Retrieve relevant content from your Chroma DB
    results = search(question)
    
    # Step 2: Format context from search results
    context_parts = []
    for i, (content, page_number) in enumerate(results, 1):
        context_parts.append(f"[Page {page_number}]: {content}")
    
    context = "\n\n".join(context_parts)

    # Step 3: Build the prompt
    prompt = f"""
Tu es un assistant intelligent. 
Réponds de manière claire et concise à la question suivante, en te basant uniquement sur le contexte fourni.

### Contexte :
{context}

### Question :
{question}

### Réponse :
"""

    # Step 4: Send to LLM
    response = llm.invoke([HumanMessage(content=prompt)])
    
    return response.content

# Example usage
if __name__ == "__main__":
    question = "Qu'est-ce que la valence ?"
    answer = answer_question(question)
    print("\n--- Réponse générée ---\n")
    print(answer)
