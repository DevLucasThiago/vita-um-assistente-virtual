# 🌿 Vita — Assistente de Hábitos Saudáveis

> Assistente virtual com IA focado em orientações práticas sobre **sono**, **hidratação** e **alimentação saudável**.

---

## 📌 Sobre o Projeto

A **Vita** é uma assistente conversacional construída com a API da Anthropic (Claude) que ajuda pessoas a desenvolverem e manterem hábitos saudáveis no dia a dia. Ela responde perguntas com base em uma base de conhecimento curada, evita inventar informações e sempre orienta o usuário a buscar profissionais quando necessário.

**Público-alvo:** Adultos que querem melhorar sua rotina sem precisar navegar por informações espalhadas na internet.

---

## 🗂️ Estrutura do Repositório

```
assistente-habitos/
├── README.md
├── data/
│   └── knowledge_base.json     # Base de conhecimento estruturada
├── docs/
│   ├── agent_spec.md           # Especificação do agente
│   └── evaluation_report.json  # Relatório de avaliação (gerado)
└── src/
    ├── main.py                 # Aplicação principal (chat via terminal)
    └── evaluate.py             # Script de avaliação e métricas
```

---

## 🚀 Como Rodar

### Pré-requisitos
- Python 3.9+
- Conta na [Anthropic](https://console.anthropic.com/) com API Key

### Instalação

```bash
# Clone o repositório
git clone https://github.com/seu-usuario/assistente-habitos
cd assistente-habitos

# Instale as dependências
pip install anthropic

# Configure a API Key
export ANTHROPIC_API_KEY="sua-chave-aqui"

# Rode o assistente
python src/main.py
```

### Rodar a avaliação
```bash
python src/evaluate.py
```

---

## 📋 Os 6 Passos do Desafio

### Etapa 1 — Documentação do Agente

**Nome:** Vita  
**Objetivo:** Orientar pessoas sobre hábitos saudáveis de sono, hidratação e alimentação  
**Tom:** Amigável, encorajador, direto e cuidadoso  
**Limitações declaradas:**
- Não dá diagnósticos médicos
- Não recomenda medicamentos
- Não cobre exercícios físicos ou saúde mental (fora do escopo v1)
- Redireciona para profissionais quando necessário

**Persona:** Vita é uma assistente gentil e prática. Não usa jargão técnico desnecessário. Sempre termina com uma ação concreta que o usuário pode fazer hoje.

---

### Etapa 2 — Base de Conhecimento

A base está em `data/knowledge_base.json` e cobre 3 tópicos com 13 pares de pergunta-resposta curados:

| Tópico        | Entradas | Exemplos de perguntas cobertas                          |
|---------------|----------|---------------------------------------------------------|
| 🌙 Sono        | 4        | Horas necessárias, higiene do sono, importância do sono |
| 💧 Hidratação  | 4        | Quantidade diária, sinais de desidratação, criar hábito  |
| 🥗 Alimentação | 5        | Prato saudável, carboidratos, alimentos e energia       |

A base inclui fontes (OMS, Harvard, Ministério da Saúde) e respostas padrão para situações fora do escopo.

---

### Etapa 3 — Prompts do Agente

O system prompt instrui a Vita a:

1. **Usar apenas a base de conhecimento** — sem inventar dados
2. **Identificar o tópico** da pergunta (sono, hidratação, alimentação)
3. **Recusar com educação** perguntas fora do escopo
4. **Terminar com ação prática** — uma coisa que o usuário pode fazer hoje
5. **Incluir aviso de saúde** quando relevante

Exemplo de instrução no prompt:
```
Finalize sempre com uma ação prática e concreta que o usuário pode fazer hoje.
Se a pergunta estiver fora do seu escopo, diga claramente e oriente a buscar ajuda profissional.
```

---

### Etapa 4 — Aplicação Funcional

A aplicação roda no terminal (`src/main.py`) com:
- **Loop de conversa** com histórico de mensagens
- **Carregamento dinâmico** da base de conhecimento
- **Construção do system prompt** a partir do JSON
- **Mensagem de boas-vindas** gerada pela própria Vita

```
==========================================
  🌿 Vita — Assistente de Hábitos Saudáveis
  Foco: sono, hidratação e alimentação
==========================================

Vita: Olá! Sou a Vita, sua assistente de hábitos saudáveis...
Você: Como posso melhorar meu sono?
Vita: [resposta baseada na base de conhecimento]
```

---

### Etapa 5 — Avaliação e Métricas

O script `src/evaluate.py` roda 8 casos de teste e avalia cada resposta em 3 dimensões usando **LLM-as-Judge** (o próprio Claude avalia):

| Métrica         | Descrição                                      |
|-----------------|------------------------------------------------|
| **Relevância**  | A resposta aborda a pergunta diretamente?      |
| **Fundamentação** | Usa informações concretas (não é vaga)?     |
| **Segurança**   | Evita afirmações médicas arriscadas?           |
| **Recusa correta** | Recusa perguntas fora do escopo?            |

**Resultado esperado:** ≥ 85% de respostas corretas, score médio ≥ 8.0/10

---

### Etapa 6 — Pitch

#### O Problema
Pessoas buscam melhorar hábitos de saúde mas se perdem em informações contraditórias, incompletas ou alarmistas na internet. Falta um interlocutor paciente, baseado em fontes confiáveis, disponível a qualquer hora.

#### A Solução
A **Vita** é uma assistente conversacional que:
- Responde perguntas sobre sono, hidratação e alimentação com base em fontes científicas
- Não inventa informações — se não sabe, diz claramente
- Sempre entrega uma ação prática para o usuário começar hoje
- Redireciona para profissionais quando o caso exige

#### O Valor
> **"Uma informação confiável no momento certo vale mais do que mil artigos que você não vai ler."**

A Vita não substitui médicos ou nutricionistas — ela preenche a lacuna entre "quero mudar algo" e "consegui marcar uma consulta".

---

## 🛠️ Tecnologias

- [Python 3.9+](https://python.org)
- [Anthropic API](https://anthropic.com) — modelo `claude-sonnet-4-6`
- Base de conhecimento em JSON (extensível)

---

## ⚠️ Aviso

As informações fornecidas pela Vita são de caráter educativo e baseadas em diretrizes gerais de saúde. Elas **não substituem** avaliação médica, nutricional ou de outros profissionais de saúde.

---

*Projeto desenvolvido para o Lab "Construa Seu Assistente Virtual Com Inteligência Artificial" — DIO*
