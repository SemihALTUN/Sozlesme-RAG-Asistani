import os
from langchain_community.document_loaders import PyPDFLoader

def load_pdf_documents(file_path: str):

    print(f"PDF Yükleniyor: {file_path}...")

    if not os.path.exists(file_path):
        raise FileNotFoundError(f"Hata: Dosya bulunamadı -> {file_path}")

    try:
        loader = PyPDFLoader(file_path)
        docs = loader.load()
        print(f"PDF Başarıyla Yüklendi. Toplam Sayfa: {len(docs)}")
        return docs
    except Exception as e:
        print(f"PDF Yüklenirken Hata Oluştu: {e}")
        return []