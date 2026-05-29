from backend.rag import responder_pergunta

resposta, fontes = responder_pergunta(
    "Tenho risco de diabetes?"
)

print("\nRESPOSTA:\n")
print(resposta)

print("\nFONTES:\n")

for fonte in fontes:
    print(fonte)
    print("-" * 50)