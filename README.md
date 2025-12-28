# Sözleşme Rag Asistanı

**Sözleşme Rag Asistanı**, hukukçular ve bireyler için geliştirilmiş, sözleşmeleri analiz eden, riskleri tespit eden ve sesli etkileşim sunan gelişmiş bir Yapay Zeka (RAG) asistanıdır.

![Python](https://img.shields.io/badge/Python-3.10%2B-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-1.52-red)
![Gemini](https://img.shields.io/badge/Google-Gemini_AI-orange)
![LangChain](https://img.shields.io/badge/LangChain-Framework-green)

---

## Özellikler

* **Otomatik Risk Analizi:** PDF yüklendiği anda sözleşme türünü, tarafları ve risk skorunu (0-10) analiz eder ve görselleştirir.
* **Sesli Asistan:** Mikrofon aracılığıyla sesli soru sorabilir ve AI'ın cevaplarını sesli olarak dinleyebilirsiniz.
* **RAG Teknolojisi (Retrieval-Augmented Generation):** Sorularınızı genel geçer bilgilerle değil, *sadece* yüklediğiniz sözleşme içeriğine dayanarak cevaplar.
* **Hata Toleransı:** API kesintileri, boş mesajlar veya hatalı dosya yüklemelerine karşı korumalıdır.
* **Modern Arayüz:** Sabit sohbet çubuğu (Sticky Footer), özel CSS ile tasarlanmış bilgi kartları ve kullanıcı dostu deneyim.

## Kullanılan Teknolojiler

Bu proje, modern yapay zeka ve yazılım geliştirme araçları kullanılarak inşa edilmiştir:

| Kategori | Teknoloji / Kütüphane | Açıklama |
|----------|----------------------|----------|
| **Frontend & UI** | `Streamlit` | Kullanıcı arayüzü ve etkileşimli bileşenler. |
| **LLM (Yapay Zeka)** | `Google Gemini 1.5 Flash` | Sözleşme analizi ve metin üretimi. |
| **Orchestration** | `LangChain` | RAG zincirinin kurulması ve yönetimi. |
| **Veritabanı** | `ChromaDB` | Vektör tabanlı veri saklama ve arama. |
| **Ses İşleme** | `SpeechRecognition`, `gTTS`, `PyAudio` | Sesli komut alma ve metni sese çevirme. |
| **Veri İşleme** | `PyPDF` | PDF dokümanlarını okuma ve metne dönüştürme. |