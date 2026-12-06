# Gerar narração por IA (sem API paga)

O repositório agora inclui um gerador de voz independente do Claude. O Claude pode escrever o roteiro; o GitHub Actions ou qualquer ambiente com Python pode transformar esse texto em áudio.

## Voz padrão
- Português brasileiro
- Voz masculina: **Cadu (Piper TTS)**
- Modelo aberto, sem chave de API
- Saída WAV

## Como usar

Instale a dependência:

```bash
python -m pip install piper-tts
```

Passe o texto diretamente:

```bash
python gerar_voz.py --texto "Este é um teste de narração." --saida narracao.wav
```

Ou use um arquivo de roteiro:

```bash
python gerar_voz.py --arquivo roteiro.txt --saida narracao.wav
```

Na primeira execução, o script baixa o modelo Cadu e o arquivo de configuração. Depois, reutiliza os arquivos locais.

## Integração com o fluxo do canal

Os workflows `.github/workflows/gerar-short-do-dia.yml` e `.github/workflows/gerar-video-longo-do-mes.yml` também foram configurados para baixar e usar a voz masculina Cadu. Assim, a narração é criada durante a geração do vídeo, sem depender de o Claude produzir áudio diretamente.

## Observações
- O script gera WAV; o FFmpeg pode converter para AAC/MP3 ou incorporar a narração ao vídeo.
- É necessário acesso à internet na primeira execução para baixar o modelo.
- Piper é um sintetizador de voz: revise a pronúncia de nomes próprios, siglas e números antes de publicar.
