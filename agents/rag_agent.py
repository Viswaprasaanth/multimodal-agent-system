from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

DB_PATH = "vector_store/chroma_db"

embeddings = OpenAIEmbeddings()

vectordb = Chroma(
    persist_directory=DB_PATH,
    embedding_function=embeddings
)

def rag_agent(query):

    docs = vectordb.similarity_search(query, k=3)

    context = "\n".join([doc.page_content for doc in docs])

    return context