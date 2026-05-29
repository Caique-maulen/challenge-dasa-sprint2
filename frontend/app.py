import streamlit as st

st.set_page_config(page_title="Genera AI Assistant", page_icon="🧬")

st.title("🧬 Genera AI Assistant")

st.warning(
    "As respostas possuem caráter informativo e não substituem avaliação médica profissional."
)

st.write("Protótipo de chat para consulta de relatório genético estruturado.")

pergunta = st.text_input("Digite sua pergunta sobre o relatório:")

if st.button("Perguntar"):
    if pergunta:
        st.subheader("Resposta da IA")

        st.write("""
        Com base no relatório genético simulado, foi identificada uma predisposição genética moderada para Diabetes Tipo 2.

        Isso não significa que o paciente possui a doença. A informação deve ser interpretada apenas como um indicativo genético e não substitui avaliação médica.
        """)

        st.subheader("Trechos usados como fonte")

        st.info("""
        Categoria: Saúde
        Condição: Diabetes Tipo 2
        Risco: Moderado
        Descrição: Foram encontrados marcadores genéticos associados a maior predisposição para diabetes tipo 2.
        """)
    else:
        st.error("Digite uma pergunta antes de continuar.")