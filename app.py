import streamlit as st
import joblib

st.set_page_config(page_title="Twitter Duygu Analizi", page_icon="💬")

st.title("💬 Yorum Duygu Analizi")
st.write("Bir metin gir, model pozitif mi negatif mi nötr mü olduğunu tahmin etsin.")

@st.cache_resource
def model_yukle():
    vectorizer = joblib.load("vectorizer.pkl")
    model = joblib.load("model.pkl")
    return vectorizer, model

vectorizer, model = model_yukle()

yorum = st.text_input(
    "Metin gir:",
    placeholder="Örn: Bu telefon aşırı güzel"
)

if st.button("Tahmin Et"):
    if not yorum.strip():
        st.warning("Lütfen bir metin gir.")
    else:
        vektor = vectorizer.transform([yorum.strip()])
        tahmin = model.predict(vektor)[0]

        if tahmin == 1:
            st.success("Pozitif 😀")
        elif tahmin == 0:
            st.info("Nötr 😐")
        else:
            st.error("Negatif 😡")
