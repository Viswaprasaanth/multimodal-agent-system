from langchain_openai import ChatOpenAI
from dotenv import load_dotenv
import os

load_dotenv()


llm = ChatOpenAI(model="gpt-3.5-turbo", api_key = os.getenv("OPENAI_API_KEY"))

def reasoning_agent(query, vision_result, rag_docs):

    prompt = f"""
    User question: {query}

    Vision result: {vision_result}

    Retrieved documents: {rag_docs}

    Provide a final answer.
    """

    response = llm.invoke(prompt)

    return response.content