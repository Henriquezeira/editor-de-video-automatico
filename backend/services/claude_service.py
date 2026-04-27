import anthropic
import json
import os
from dotenv import load_dotenv

load_dotenv()

client = anthropic.Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])

LAYOUT_DESCRIPTIONS = """
Layouts disponíveis:
- A (FullScreen): Tela cheia com frase de impacto. Para afirmações centrais.
- B (LowerThird): Rosto full + texto embaixo. Para apresentação e contexto.
- C+ (Split): Painel acima + rosto abaixo. Para pontos com desenvolvimento.
- D (SplitVertical): Comparativo lado a lado. Para contrastes e comparações.
- E (Card): Card numerado com ícone. Para listas sequenciais.
- F (Message): Mensagem estilo WhatsApp. Para simular conversas ou diálogos.
- G (Number): Número animado em destaque. Para estatísticas e resultados.
- H (Flow): Fluxo de passos vertical. Para processos e sequências.
- I (CTA): Call to action com palavra pulsante. Para fechamento e convite.
- BONECO: Stick figures animados. Para situações e narrativas visuais.
"""

def plan_scenes(subtitles: list[dict]) -> list[dict]:
    subtitle_list = "\n".join(
        f"[{s['index']}] {s['text']}"
        for s in subtitles
    )
    
    prompt = f"""Você é o melhor editor de vídeo do mundo para conteúdo viral no TikTok e Instagram Reels.

Seu trabalho é criar uma experiência visual IMPACTANTE e PROFISSIONAL usando overlays sobre o vídeo.

REGRAS DE OURO:
1. O vídeo do apresentador SEMPRE aparece. Os elementos são OVERLAYS por cima, nunca substituem o rosto.
2. Use NO MÁXIMO 6 cenas para vídeos curtos, 10 para longos. Menos é mais.
3. Cada cena deve ter um propósito claro — não repita layouts.
4. Textos CURTOS e IMPACTANTES — máximo 5 palavras no texto principal.
5. Cores vibrantes e contrastantes com o vídeo escuro.
6. A primeira cena SEMPRE é B (LowerThird) para apresentar quem está falando.
7. A última cena SEMPRE é I (CTA) para engajamento.

LAYOUTS DISPONÍVEIS (todos são overlays sobre o vídeo):
- B (LowerThird): Barra elegante no rodapé com nome/contexto. MELHOR para abertura e introdução de tópicos.
- C+ (Split): Painel semitransparente no topo com ícone + texto, rosto embaixo. MELHOR para revelar informações importantes.
- E (Card): Card flutuante lateral com número e ícone. MELHOR para listas e passos sequenciais.
- G (Number): Número gigante animado centralizado sobre o vídeo semitransparente. MELHOR para estatísticas chocantes.
- I (CTA): Botão pulsante no centro. APENAS para o final.
- D (SplitVertical): Dois painéis lado a lado. APENAS para comparações diretas (Antes/Depois, X vs Y).

EVITE: BONECO (parece amador), A (FullScreen tapa o rosto), H (Flow é confuso).

PALETA DE CORES PROFISSIONAL:
- Laranja vibrante: #FF6B35
- Azul elétrico: #00D4FF  
- Verde neon: #00FF88
- Roxo premium: #8B5CF6
- Amarelo ouro: #FFD700
- Rosa choque: #FF0080

LEGENDAS DO VÍDEO:
{subtitle_list}

INSTRUÇÕES FINAIS:
- Analise o CONTEÚDO e crie cenas que AMPLIFICAM a mensagem
- start_index deve apontar para a legenda onde o tópico começa
- Espaçe bem as cenas — não coloque duas cenas seguidas no mesmo segundo
- O "subtext" deve complementar, não repetir o "text"

Responda APENAS com JSON puro, sem markdown, sem backticks:
{{"scenes": [{{"start_index": 0, "layout": "B", "text": "texto curto aqui", "subtext": "complemento opcional", "icon": "🎯", "color": "#FF6B35"}}]}}"""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=2000,
        messages=[{"role": "user", "content": prompt}]
    )
    
    raw = message.content[0].text.strip()
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()
    
    data = json.loads(raw)
    return data["scenes"]


def analyze_sentiment(subtitles: list[dict]) -> list[dict]:
    texts = [s["text"] for s in subtitles]
    batch = "\n".join(f"[{i}] {t}" for i, t in enumerate(texts))
    
    prompt = f"""Analise o sentimento de cada frase abaixo.
Responda APENAS com JSON puro, sem markdown, sem backticks, sem explicações.
Formato exato: {{"sentiments": ["positive", "negative", "neutral", ...]}}

FRASES:
{batch}"""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=1000,
        messages=[{"role": "user", "content": prompt}]
    )
    
    raw = message.content[0].text.strip()
    
    # Remove markdown se vier mesmo assim
    if raw.startswith("```"):
        raw = raw.split("```")[1]
        if raw.startswith("json"):
            raw = raw[4:]
    raw = raw.strip()
    
    data = json.loads(raw)
    sentiments = data["sentiments"]
    
    for i, subtitle in enumerate(subtitles):
        if i < len(sentiments):
            subtitle["sentiment"] = sentiments[i]
    
    return subtitles


def refine_scene(scene: dict, instruction: str, subtitles: list[dict]) -> dict:
    subtitle_list = "\n".join(
        f"[{s['index']}] {s['text']}"
        for s in subtitles[max(0, scene['start_index']-2):scene['start_index']+5]
    )
    
    prompt = f"""Você está refinando UMA cena de um vídeo.

Cena atual:
{json.dumps(scene, indent=2, ensure_ascii=False)}

Contexto das legendas próximas:
{subtitle_list}

Instrução do editor: "{instruction}"

{LAYOUT_DESCRIPTIONS}

Retorne APENAS o JSON da cena atualizada, sem explicações."""

    message = client.messages.create(
        model="claude-opus-4-5",
        max_tokens=500,
        messages=[{"role": "user", "content": prompt}]
    )
    
    return json.loads(message.content[0].text)