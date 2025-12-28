import json
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import PromptTemplate


def analyze_contract_risks(text_content):
    # Güvenli model
    llm = ChatGoogleGenerativeAI(model="gemini-flash-latest", temperature=0.1)

    template = """
    Sen uzman bir hukuk asistanısın. Aşağıdaki sözleşme metnini analiz et.
    Cevabını KESİNLİKLE sadece aşağıdaki JSON formatında ver. Başka hiçbir açıklama yazma.

    {{
        "sozlesme_turu": "Kira / Satış / Hizmet vb.",
        "taraflar": "X Şirketi ve Y Şahsı",
        "risk_skoru": "10 üzerinden puan (Sadece sayı)",
        "ozet": "Sözleşmenin 1 cümlelik çok kısa özeti.",
        "riskli_maddeler": ["Madde 1: Risk açıklaması", "Madde 2: Risk açıklaması"]
    }}

    Sözleşme Metni (Kısmi):
    {text}
    """

    prompt = PromptTemplate(template=template, input_variables=["text"])
    chain = prompt | llm
    try:
        response_text = chain.invoke({"text": text_content[:2000]}).content
        cleaned_text = response_text.replace("```json", "").replace("```", "").strip()
        return json.loads(cleaned_text)
    except Exception as e:
        return {
            "sozlesme_turu": "Bilinmiyor",
            "taraflar": "-",
            "risk_skoru": "0",
            "ozet": "Analiz alınamadı.",
            "riskli_maddeler": []
        }