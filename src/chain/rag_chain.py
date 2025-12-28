import os
from dotenv import load_dotenv
from langchain_community.vectorstores import Chroma
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.chains import ConversationalRetrievalChain
from langchain.memory import ConversationBufferMemory
from src.database.vector_store import get_embedding_function

load_dotenv()

def get_rag_chain(vector_db_path):
    if not vector_db_path or not os.path.exists(vector_db_path):
        raise FileNotFoundError("Veritabanı bulunamadı!")

    embedding_function = get_embedding_function()

    vector_db = Chroma(
        persist_directory=vector_db_path,
        embedding_function=embedding_function
    )

    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0)

    memory = ConversationBufferMemory(
        memory_key="chat_history",
        return_messages=True,
        output_key="answer"
    )

    qa_chain = ConversationalRetrievalChain.from_llm(
        llm=llm,
        retriever=vector_db.as_retriever(search_kwargs={"k": 3}),
        memory=memory,
        return_source_documents=True,
        verbose=False
    )

    return qa_chain