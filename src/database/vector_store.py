import os
import uuid
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings


def get_embedding_function():
    return HuggingFaceEmbeddings(model_name="all-MiniLM-L6-v2")


def save_to_chroma(chunks):
    unique_id = uuid.uuid4().hex
    persist_directory = os.path.join(os.getcwd(), "chroma_db", unique_id)

    print(f"Yeni Vektör Veritabanı oluşturuluyor: {unique_id}")

    embedding_function = get_embedding_function()

    db = Chroma.from_documents(
        documents=chunks,
        embedding=embedding_function,
        persist_directory=persist_directory
    )

    print(f"Başarılı! Veriler şu konuma kaydedildi: {persist_directory}")

    return persist_directory