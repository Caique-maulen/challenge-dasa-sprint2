import json
from dotenv import load_dotenv
from langchain_core.documents import Document
from langchain_openai import OpenAIEmbeddings
from langchain_community.vectorstores import Chroma

load_dotenv()


def carregar_json(caminho):
    with open(caminho, "r", encoding="utf-8") as arquivo:
        return json.load(arquivo)


def transformar_em_documentos(dados):
    documentos = []

    ancestralidade = dados["ancestralidade"]

    texto_ancestralidade = f"""
    Categoria: Ancestralidade
    Europeia: {ancestralidade["europeia"]}
    Africana: {ancestralidade["africana"]}
    Indígena: {ancestralidade["indigena"]}
    """

    documentos.append(
        Document(
            page_content=texto_ancestralidade,
            metadata={"categoria": "ancestralidade"}
        )
    )

    for item in dados["saude"]:
        texto = f"""
        Categoria: Saúde
        Condição: {item["condicao"]}
        Risco: {item["risco"]}
        Descrição: {item["descricao"]}
        """

        documentos.append(
            Document(
                page_content=texto,
                metadata={"categoria": "saude"}
            )
        )

    for item in dados["bem_estar"]:
        texto = f"""
        Categoria: Bem-estar
        Tema: {item["tema"]}
        Descrição: {item["descricao"]}
        """

        documentos.append(
            Document(
                page_content=texto,
                metadata={"categoria": "bem_estar"}
            )
        )

    return documentos


def criar_base_vetorial():
    caminho_json = "data/relatorio_simulado.json"

    dados = carregar_json(caminho_json)
    documentos = transformar_em_documentos(dados)

    embeddings = OpenAIEmbeddings()

    Chroma.from_documents(
        documents=documentos,
        embedding=embeddings,
        persist_directory="vector_db"
    )

    print("Base vetorial criada com sucesso!")


if __name__ == "__main__":
    criar_base_vetorial()