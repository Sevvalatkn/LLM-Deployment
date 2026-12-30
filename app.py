
import streamlit as st
import time
from llama_cpp import Llama

MODEL_NAME = "Qwen/Qwen2.5-1.5B-Instruct-GGUF"

st.set_page_config(
    page_title="Yapay Zeka Sohbet",
    page_icon="🤖"
)

st.title("Yapay Zeka Sohbet Uygulaması")

@st.cache_resource
def load_model():
    return Llama.from_pretrained(
        repo_id=MODEL_NAME,
        filename="*q4_k_m.gguf",
        n_ctx=2048,
        n_threads=2,
        n_gpu_layers=0,
        chat_format="chatml",
        verbose=False
    )

with st.spinner("Yapay zeka modeli yükleniyor..."):
    model = load_model()

st.success("Model başarıyla yüklendi!")
st.write("Çalışma cihazı: CPU")

if "messages" not in st.session_state:
    st.session_state.messages = [
        {
            "role": "system",
            "content": (
                "Sen yardımcı ve bilgili bir yapay zeka "
                "asistanısın. Türkçe, kısa, anlaşılır ve "
                "doğru cevaplar ver. Bilmediğin bilgileri uydurma."
            )
        }
    ]

with st.form("chat_form", clear_on_submit=True):
    user_input = st.text_input(
        "Mesajınızı yazın:", max_chars=500
    )
    send = st.form_submit_button("Gönder")

if send and user_input.strip():
    st.session_state.messages.append({
        "role": "user",
        "content": user_input.strip()
    })

    messages = (
        st.session_state.messages[:1]
        + st.session_state.messages[1:][-5:]
    )

    start = time.perf_counter()

    with st.spinner("Cevap hazırlanıyor..."):
        output = model.create_chat_completion(
            messages=messages,
            max_tokens=100,
            temperature=0.0,
            repeat_penalty=1.1
        )

    response = output["choices"][0]["message"]["content"]
    elapsed = time.perf_counter() - start

    st.session_state.messages.append({
        "role": "assistant",
        "content": response,
        "elapsed": elapsed
    })

for message in st.session_state.messages[1:]:
    if message["role"] == "user":
        st.write("**Sen:**", message["content"])
    else:
        st.write("**Yapay Zeka:**", message["content"])
        if "elapsed" in message:
            st.caption(
                f'Cevap süresi: {message["elapsed"]:.1f} saniye'
            )
