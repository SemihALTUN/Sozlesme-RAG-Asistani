from langchain_text_splitters import RecursiveCharacterTextSplitter


def split_documents(documents, chunk_size=1000, chunk_overlap=200):
    print("Dökümanlar parçalara bölünüyor (Chunking)...")

    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap,
        separators=["\n\n", "\n", " ", ""]
    )

    splits = text_splitter.split_documents(documents)
    print(f"Bölme İşlemi Tamamlandı. Toplam Parça Sayısı: {len(splits)}")

    if len(splits) > 0:
        print(
            f"\n--- Örnek Parça (İlk 200 karakter) ---\n{splits[0].page_content[:200]}...\n---------------------------------------")

    return splits