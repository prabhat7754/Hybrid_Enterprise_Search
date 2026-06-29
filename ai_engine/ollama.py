import requests

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "llama3.2:3b"


def ask_ollama(question, context):
    """
    Send the retrieved context to Ollama and return the final answer.
    """

    prompt = f"""
You are an AI assistant.

Answer the user's question ONLY using the information provided below.

If the answer is not present in the context, reply:
"I could not find the answer in the document."

-------------------------
Context:

{context}

-------------------------

Question:

{question}

Answer:
"""

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False
    }

    try:
        response = requests.post(
            OLLAMA_URL,
            json=payload,
            timeout=120
        )

        response.raise_for_status()

        result = response.json()

        return result["response"]

    except Exception as e:
        return f"Ollama Error: {str(e)}"