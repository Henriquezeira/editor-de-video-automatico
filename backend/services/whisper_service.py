import whisper
import re

model = whisper.load_model("base")

FILLER_WORDS = [
    'é', 'é é', 'ã', 'ahn', 'ahm', 'hm', 'hmm', 'eh',
    'então', 'tipo', 'assim', 'né', 'tá', 'tá bom',
    'enfim', 'bom', 'ok', 'certo', 'e aí', 'e aí...',
    'e', 'ou', 'mas', '...', 'e...', 'é...', 'então...'
]

def is_bad_subtitle(text: str) -> bool:
    """Filtra legendas ruins — repetições, palavras soltas, ruídos."""
    text = text.strip()
    
    # Muito curta (1-2 palavras vazias)
    if len(text.split()) <= 1 and text.lower().rstrip('.') in FILLER_WORDS:
        return True
    
    # Só reticências ou pontuação
    if re.match(r'^[.\s…!?]+$', text):
        return True
    
    # Frase incompleta — termina com palavra de ligação
    words = text.lower().split()
    connectors = ['e', 'ou', 'mas', 'que', 'de', 'do', 'da', 'um', 'uma', 'o', 'a', 'para', 'com', 'em']
    if words and words[-1] in connectors:
        return True
    
    return False

def is_repeated(text: str, previous_subtitles: list[dict]) -> bool:
    """Detecta repetição com a legenda anterior."""
    if not previous_subtitles:
        return False
    
    prev_text = previous_subtitles[-1]['text'].lower().strip()
    curr_text = text.lower().strip()
    
    # Texto idêntico
    if prev_text == curr_text:
        return True
    
    # Uma contém a outra (repetição parcial)
    if prev_text in curr_text or curr_text in prev_text:
        return True
    
    # Mais de 70% das palavras em comum
    prev_words = set(prev_text.split())
    curr_words = set(curr_text.split())
    if prev_words and len(prev_words & curr_words) / len(prev_words) > 0.7:
        return True
    
    return False

def transcribe_video(video_path: str) -> list[dict]:
    result = model.transcribe(
        video_path,
        word_timestamps=True,
        language="pt"
    )
    
    subtitles = []
    index = 0
    
    for segment in result["segments"]:
        words = segment.get("words", [])
        chunk = []
        
        for word in words:
            chunk.append(word)
            if len(chunk) >= 5:
                text = " ".join(w["word"].strip() for w in chunk)
                
                # Filtra lixo
                if not is_bad_subtitle(text) and not is_repeated(text, subtitles):
                    subtitles.append({
                        "index": index,
                        "start": chunk[0]["start"],
                        "end": chunk[-1]["end"],
                        "text": text,
                        "sentiment": "neutral"
                    })
                    index += 1
                
                chunk = []
        
        # Chunk final do segmento
        if chunk:
            text = " ".join(w["word"].strip() for w in chunk)
            if not is_bad_subtitle(text) and not is_repeated(text, subtitles):
                subtitles.append({
                    "index": index,
                    "start": chunk[0]["start"],
                    "end": chunk[-1]["end"],
                    "text": text,
                    "sentiment": "neutral"
                })
                index += 1
    
    # Re-indexa depois de filtrar
    for i, sub in enumerate(subtitles):
        sub["index"] = i
    
    return subtitles