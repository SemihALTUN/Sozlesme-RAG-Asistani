import sys
import os
import shutil
import time

sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), '..')))

import streamlit as st
from dotenv import load_dotenv

from src.chain.rag_chain import get_rag_chain
from src.ingestion.pdf_loader import load_pdf_documents
from src.ingestion.text_splitter import split_documents
from src.database.vector_store import save_to_chroma
from src.utils.analysis import analyze_contract_risks
from src.utils.voice import record_audio, text_to_speech

st.set_page_config(page_title="Sözleşme Asistanı", page_icon="", layout="wide")
load_dotenv()

st.markdown("""
<style>
    .metric-card {
        background-color: rgba(255, 255, 255, 0.05);
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        padding: 15px;
        margin-bottom: 15px;
    }
    .metric-label { font-size: 14px; color: #aaaaaa; display: block; }
    .metric-value { font-size: 24px; font-weight: bold; color: #ffffff; display: block; }

    .main .block-container { padding-bottom: 120px; }

    div[data-testid="stHorizontalBlock"]:has(div#footer-anchor) {
        position: fixed;
        bottom: 0;
        left: 0;
        width: 100%;
        background-color: #0e1117;
        padding: 15px 20px;
        z-index: 99999;
        border-top: 1px solid rgba(255, 255, 255, 0.2);
        display: flex;
        align-items: center;
    }

    @media (min-width: 992px) {
        div[data-testid="stHorizontalBlock"]:has(div#footer-anchor) {
            left: 21rem;
            width: calc(100% - 21rem);
        }
    }

    div[data-testid="stHorizontalBlock"]:has(div#footer-anchor) button {
        transform: translateY(-8px) !important;
        border: 1px solid rgba(255,255,255,0.2) !important;
    }

    div[data-testid="stHorizontalBlock"]:has(div#footer-anchor) .stTextInput input {
        border-radius: 10px;
    }
</style>
""", unsafe_allow_html=True)

st.title("Sözleşme Asistanı")

if "chain" not in st.session_state: st.session_state.chain = None
if "messages" not in st.session_state: st.session_state.messages = []
if "analysis_data" not in st.session_state: st.session_state.analysis_data = None
if "processing_done" not in st.session_state: st.session_state.processing_done = False
if "current_file_text" not in st.session_state: st.session_state.current_file_text = ""
if "user_input" not in st.session_state: st.session_state.user_input = ""
if "widget_input" not in st.session_state: st.session_state.widget_input = ""

with st.sidebar:
    st.header("Dosya İşlemleri")
    uploaded_file = st.file_uploader("Sözleşme Yükle (PDF)", type="pdf", accept_multiple_files=False)

    if uploaded_file:
        if st.button("Veriyi İşle ve Analiz Et"):
            with st.spinner("İşleniyor..."):
                temp_dir = "data/raw"
                if os.path.exists(temp_dir): shutil.rmtree(temp_dir)
                os.makedirs(temp_dir)
                file_path = os.path.join(temp_dir, uploaded_file.name)
                with open(file_path, "wb") as f:
                    f.write(uploaded_file.getbuffer())

                docs = load_pdf_documents(file_path)
                chunks = split_documents(docs)
                db_path = save_to_chroma(chunks)
                st.session_state.chain = get_rag_chain(db_path)

                if docs:
                    st.session_state.current_file_text = docs[0].page_content
                    try:
                        data = analyze_contract_risks(docs[0].page_content)
                        st.session_state.analysis_data = data
                    except:
                        st.session_state.analysis_data = None

                st.session_state.processing_done = True
                st.session_state.messages = []
                st.success("Hazır!")
                time.sleep(1)
                st.rerun()

    if st.session_state.analysis_data:
        st.divider()
        st.subheader("Hızlı Bakış")
        data = st.session_state.analysis_data

        try:
            score = int(data.get('risk_skoru', 0))
            risk_color = "#ff4b4b" if score > 5 else "#00c853"
        except:
            score, risk_color = "?", "#ffffff"

        st.markdown(f"""
        <div class="metric-card"><span class="metric-label">Risk Skoru</span><span class="metric-value" style="color: {risk_color}">{score}/10</span></div>
        <div class="metric-card"><span class="metric-label">Tür</span><span class="metric-value">{data.get('sozlesme_turu', '-')}</span></div>
        """, unsafe_allow_html=True)
        st.caption(f"**Taraflar:** {data.get('taraflar', '-')}")
        with st.expander("Riskler"):
            for r in data.get('riskli_maddeler', []): st.write(f"- {r}")
        if st.button("Sıfırla"):
            st.session_state.processing_done = False
            st.session_state.analysis_data = None
            st.rerun()

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

def submit():
    st.session_state.user_input = st.session_state.widget_input
    try:
        st.session_state.widget_input = ""
    except Exception:
        pass

footer_cols = st.columns([1, 12, 1])

with footer_cols[0]:
    st.markdown('<div id="footer-anchor"></div>', unsafe_allow_html=True)
    if st.button("🎙️", key="mic_btn"):
        voice_text = record_audio()
        if voice_text: st.session_state.user_input = voice_text

with footer_cols[1]:
    st.text_input(
        "Mesajınız...",
        key="widget_input",
        on_change=submit,
        label_visibility="collapsed",
        placeholder="Sözleşme hakkında bir soru sorun..."
    )

with footer_cols[2]:
    if st.button("➤", key="send_btn"):
        submit()

if st.session_state.user_input:
    prompt = st.session_state.user_input.strip()
    st.session_state.user_input = ""

    if not prompt:
        st.warning("Lütfen boş mesaj göndermeyin.")

    elif st.session_state.chain is None:
        st.error("Lütfen önce sol taraftan bir PDF dosyası yükleyin ve 'Veriyi İşle' butonuna basın.")

    else:
        st.session_state.messages.append({"role": "user", "content": prompt})
        st.rerun()

if st.session_state.messages and st.session_state.messages[-1]["role"] == "user":
    should_answer = True
    if len(st.session_state.messages) > 1 and st.session_state.messages[-1]["role"] == st.session_state.messages[-2][
        "role"]:
        should_answer = False

    if should_answer:
        last_msg = st.session_state.messages[-1]["content"]

        with st.chat_message("assistant"):
            mp = st.empty()
            mp.markdown("Thinking...")

            try:
                if st.session_state.chain:
                    res = st.session_state.chain({"question": last_msg})
                    ans = res['answer']
                    mp.markdown(ans)
                    st.session_state.messages.append({"role": "assistant", "content": ans})

                    af = text_to_speech(ans)
                    if af: st.audio(af, format="audio/mp3", autoplay=True)
                else:
                    mp.error("Zincir koptu. Lütfen dosyayı tekrar yükleyin.")
            except Exception as e:
                mp.error(f"Beklenmeyen bir hata oluştu: {e}")