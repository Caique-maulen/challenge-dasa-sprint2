# Genera AI Assistant — Sprint 2

## Descrição

Projeto desenvolvido para o Challenge DASA/Genera.

A solução propõe um assistente inteligente para interpretação de relatórios genéticos, utilizando conceitos de RAG, embeddings, busca semântica e IA generativa.

## Problema

Relatórios genéticos possuem informações importantes, mas são apresentados em PDF com linguagem técnica, dificultando a compreensão pelo paciente.

## Solução

O sistema transforma dados estruturados de um relatório genético em uma base consultável por IA. O usuário pode fazer perguntas em uma interface de chat e receber respostas em linguagem simples.

## Dados

Foi utilizado um relatório genético simulado em JSON, representando a saída estruturada esperada da etapa anterior do projeto.

## Arquitetura

JSON Simulado → Embeddings → ChromaDB → Retriever → LLM → Chat Streamlit

## Tecnologias

- Python
- Streamlit
- LangChain
- ChromaDB
- OpenAI
- RAG

## Estrutura do Projeto

```text
challenge-dasa-sprint2/
├── backend/
│   ├── ingestao.py
│   ├── prompts.py
│   └── rag.py
├── data/
│   └── relatorio_simulado.json
├── docs/
│   ├── arquitetura.md
│   ├── governanca.md
│   └── testes.md
├── frontend/
│   └── app.py
├── vector_db/
├── requirements.txt
└── README.md