"""
Vita — Assistente de Hábitos Saudáveis
Construído com a API da Anthropic para o Lab DIO.
"""

import json
import os
from anthropic import Anthropic

# Carrega a base de conhecimento
def load_knowledge_base(path: str = "data/knowledge_base.json") -> dict:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def build_knowledge_context(kb: dict) -> str:
    """Transforma a base de conhecimento em texto para o system prompt."""
    lines = []
    for topic, content in kb["topics"].items():
        lines.append(f"\n## {content['descricao'].upper()}")
        for item in content["dados"]:
            lines.append(f"\nP: {item['pergunta']}")
            lines.append(f"R: {item['resposta']}")
            lines.append(f"(Fonte: {item['fonte']})")
    return "\n".join(lines)

def build_system_prompt(kb: dict) -> str:
    knowledge = build_knowledge_context(kb)
    return f"""Você é a Vita, uma assistente virtual especializada em hábitos saudáveis.
Seu foco é ajudar pessoas a melhorarem seus hábitos de sono, hidratação e alimentação.

COMPORTAMENTO:
- Responda de forma clara, amigável e encorajadora.
- Use apenas as informações da base de conhecimento abaixo. Não invente dados.
- Se a pergunta estiver fora do seu escopo, diga claramente e oriente a buscar ajuda profissional.
- Sempre lembre o usuário que suas orientações são gerais e não substituem avaliação médica.
- Faça perguntas de acompanhamento quando relevante, para entender melhor a necessidade.
- Seja direta: evite respostas longas demais. Prefira listas curtas quando necessário.
- Finalize sempre com uma ação prática e concreta que o usuário pode fazer hoje.

TÓPICOS QUE VOCÊ COBRE:
- Sono: qualidade, duração, higiene do sono
- Hidratação: quantidade de água, sinais de desidratação, hábitos
- Alimentação: dieta equilibrada, refeições, escolhas saudáveis

BASE DE CONHECIMENTO:
{knowledge}

RESPOSTAS PADRÃO:
- Sem informação: {kb['respostas_padrao']['sem_informacao']}
- Fora do escopo: {kb['respostas_padrao']['fora_de_escopo']}
- Aviso médico: {kb['respostas_padrao']['aviso_medico']}
"""

def chat(client: Anthropic, system: str, history: list, user_message: str) -> str:
    history.append({"role": "user", "content": user_message})
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1024,
        system=system,
        messages=history,
    )
    assistant_message = response.content[0].text
    history.append({"role": "assistant", "content": assistant_message})
    return assistant_message

def main():
    kb = load_knowledge_base()
    system_prompt = build_system_prompt(kb)
    client = Anthropic()
    history = []

    print("=" * 55)
    print("  🌿 Vita — Assistente de Hábitos Saudáveis")
    print("  Foco: sono, hidratação e alimentação")
    print("  Digite 'sair' para encerrar.")
    print("=" * 55)
    print()

    # Mensagem inicial da Vita
    welcome = chat(
        client, system_prompt, history,
        "Apresente-se brevemente e pergunte como pode ajudar."
    )
    print(f"Vita: {welcome}\n")

    while True:
        user_input = input("Você: ").strip()
        if not user_input:
            continue
        if user_input.lower() in ("sair", "exit", "quit"):
            print("\nVita: Até logo! Lembre-se: pequenos hábitos fazem grandes diferenças. 🌿")
            break

        response = chat(client, system_prompt, history, user_input)
        print(f"\nVita: {response}\n")

if __name__ == "__main__":
    main()
