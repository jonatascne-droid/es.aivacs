---
name: voz-clonada
description: "Narração em espanhol com a voz de uma pessoa clonada a partir de 10 a 20 s de áudio, grátis e na própria sessão (Chatterbox, sem chave e sem cota). Use para 'clonar minha voz', 'narração com a minha voz', 'voz do cliente', quando a cota da voz do Google acabar, ou como alternativa grátis ao ElevenLabs."
argument-hint: "<amostra de voz> <texto, roteiro ou projeto>"
---

# Voz clonada

Narração com voz clonada usando o [Chatterbox Multilingual](https://github.com/resemble-ai/chatterbox) (Resemble AI, MIT, uso comercial liberado), rodando no processador da sessão na nuvem. Nada é instalado no computador do Jhony, sem chave e sem cota diária.

`SKILL_DIR` é a pasta deste arquivo.

## 1. Instalar (uma vez por sessão, ~1 min)

```bash
bash "$SKILL_DIR/scripts/instalar.sh"
PY="$HOME/.cache/voz-clonada/venv/bin/python"
```

O modelo (~2 GB) baixa do Hugging Face no primeiro uso.

## 2. A amostra de voz

- **10 a 20 s** de fala natural e contínua, sem música nem barulho, de preferência no idioma da narração. Um áudio de WhatsApp serve (o script converte qualquer formato e usa só os primeiros 20 s).
- **Onde guardar:** a voz é dado pessoal e este repositório é público. Amostras do Jhony e de clientes ficam no repositório privado `jonatascne-droid/Mi-auto-trading`, pasta `aivacs/vozes/`, como as fotos. Nunca em `es.aivacs`. A do Jhony é `aivacs/vozes/jhony-pt.m4a` (29 s, português); o `README.md` da pasta lista as amostras e as autorizações.
- **Voz de cliente:** só com autorização por escrito dele para clonar e usar a voz.

## 3. Narrar

```bash
# texto solto (uma fala por frase)
"$PY" "$SKILL_DIR/scripts/narrar.py" --amostra voz.ogg --texto "¿Tu caldera tiene más de 15 años? ..." --saida narracion.wav
# roteiro com uma fala por linha
"$PY" "$SKILL_DIR/scripts/narrar.py" --amostra voz.ogg --arquivo roteiro.txt --saida narracion.wav
# projeto de Reel do aivacs-estudio: gera assets/voice/full.wav a partir do audio_request.json
"$PY" "$SKILL_DIR/scripts/narrar.py" --amostra voz.ogg --projeto <projeto>
python3 .claude/skills/aivacs-estudio/scripts/tts_align.py <projeto> --reuse
```

Depois do `tts_align.py --reuse` o Reel segue igual ao da voz do Gemini (faixa por fala e tempo de cada palavra).

- **Velocidade (testado em 11/12/2026, 4 núcleos):** ~23 s para carregar o modelo e uns 5 s de processamento por segundo de áudio. Um Reel de 35 s leva uns 3 minutos.
- **Ajustes:** `--expressao` 0.3 (calmo) a 0.8 (animado), padrão 0.5. `--cfg` mais baixo (0.3) deixa a fala mais pausada e passa menos o sotaque da amostra; use 0 se a amostra estiver em outro idioma. `--pausa` controla o silêncio entre falas (0.45 s).
- **Sem amostra**, usa a voz padrão do modelo: serve para teste, não soa como espanhol nativo.
- **Outro idioma:** a amostra pode estar em português e a narração em inglês ou espanhol (`--idioma en|es`, `--cfg 0`); fica o timbre, com um leve sotaque. Testado com a voz do Jhony em 11/12/2026.
- **Pronúncia:** escreva a marca como se fala em cada idioma. AIVACS: `Eye-vacs` em inglês, `Aivacs` em espanhol (soa "ai-bacs", natural lá). Siglas como SaaS e anglicismos como "reels" podem sair com leitura espanhola ("sahas", "rils"); troque por palavras comuns se incomodar.

## 4. Conferir antes de entregar

- Transcreva a narração (`aivacs-estudio/scripts/transcribe.py narracion.wav --language es`) e compare com o roteiro: o modelo às vezes repete ou pula uma palavra. Refaça só a fala com problema.
- Ouça com o `earshot` (`earshot describe narracion.wav`) se houver dúvida de ruído ou corte.
- A saída leva a marca d'água inaudível do Chatterbox (Perth), que identifica o áudio como gerado por IA. Nos anúncios e posts, siga a regra de rotular conteúdo feito com IA quando a plataforma ou a lei pedir.
