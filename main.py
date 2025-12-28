from src.chain.rag_chain import get_rag_chain


def main():
    print("Sözleşme Asistanı Başlatılıyor...")

    try:
        qa_chain = get_rag_chain()

        while True:
            print("\n" + "=" * 40)
            user_question = input("SORU SOR (Çıkmak için 'q' bas): ")

            if user_question.lower() == 'q':
                print("Görüşmek üzere!")
                break

            print("Dokümanlar taranıyor ve cevap üretiliyor...")

            response = qa_chain.invoke({"query": user_question})

            print("\nCEVAP:")
            print(response['result'])

            print("\nKULLANILAN KAYNAKLAR:")
            for i, doc in enumerate(response['source_documents']):
                print(f"- Kaynak {i + 1}: ...{doc.page_content[:100]}...")  # İlk 100 karakter

    except Exception as e:
        print(f"HATA: {e}")

if __name__ == "__main__":
    main()