from dotenv import load_dotenv
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from langchain_community.vectorstores import Chroma
from backend.prompts import SYSTEM_PROMPT

load_dotenv()


def carregar_retriever():

    embeddings = OpenAIEmbeddings()

    vectorstore = Chroma(
        persist_directory="vector_db",
        embedding_function=embeddings
    )

    return vectorstore.as_retriever(search_kwargs={"k": 3})


def responder_pergunta(pergunta):

    retriever = carregar_retriever()

    documentos = retriever.invoke(pergunta)

    contexto = "\n\n".join(
        [doc.page_content for doc in documentos]
    )

    prompt = f"""
    {SYSTEM_PROMPT}

    Contexto recuperado do relatório:

    {contexto}

    Pergunta do usuário:

    {pergunta}

    Responda em português.
    """

    llm = ChatOpenAI(
        model="gpt-4o-mini",
        temperature=0.2
    )

    resposta = llm.invoke(prompt)

    fontes = [
        doc.page_content
        for doc in documentos
    ]

    return resposta.content, fontes