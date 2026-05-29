# Arquitetura da Solução

A solução foi planejada com arquitetura RAG.

## Fluxo

Relatório JSON → Limpeza dos Dados → Embeddings → ChromaDB → Retriever → LLM → Chat

## Componentes

- JSON simulado: representa a saída estruturada da etapa anterior.
- Embeddings: transformam textos em vetores.
- ChromaDB: armazena os vetores.
- Retriever: busca os trechos mais relevantes.
- LLM: gera respostas em linguagem simples.
- Streamlit: interface de chat.

## Observação

A estrutura de RAG foi implementada, porém a execução completa depende de uma chave OpenAI com créditos disponíveis.