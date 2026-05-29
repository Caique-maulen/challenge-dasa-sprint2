python -m venv venv
# Governança e Segurança

O projeto utiliza dados simulados para representar um relatório genético.

## Limites do Agente

O sistema não realiza diagnósticos médicos, não prescreve medicamentos e não substitui profissionais da saúde.

## Guardrails

O agente deve:

- Responder apenas com base no relatório;
- Evitar linguagem alarmista;
- Não inventar informações;
- Informar que as respostas são apenas informativas.

## Privacidade

Dados genéticos são sensíveis. Por isso, o projeto considera:

- Uso de dados simulados;
- Anonimização;
- Controle de acesso;
- Não exposição pública de dados reais;
- Conformidade com princípios da LGPD.