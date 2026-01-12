import streamlit as st
import streamlit as st

st.set_page_config(
    page_title="Craft de Recursos - Legend of Ymir",
    page_icon="⚔️",
    layout="centered"  # ou "wide"
)

st.title("⚔️ Craft de Aço – Legend of Ymir")

col1, col2 = st.columns(2)

with col1:
    st.subheader("🔵 recursos Azuis")
    azuis_necessarios = st.number_input(
        "Recursos azuis necessários",
        min_value=0,
        step=1
    )

    azuis_atuais = st.number_input(
        "Recursos azuis que você tem",
        min_value=0,
        step=1
    )

with col2:
    st.subheader("📊 Resultado")

    if st.button("Calcular"):
        if azuis_atuais >= azuis_necessarios:
            st.success("Você já tem Recursos Azuis suficientes.")
        else:
            faltam = azuis_necessarios - azuis_atuais
            brancos = faltam * 100

            st.error(f"Recursos Azuis faltando: {faltam}")
            st.info(f"Recursos Brancos necessários: {brancos}")

