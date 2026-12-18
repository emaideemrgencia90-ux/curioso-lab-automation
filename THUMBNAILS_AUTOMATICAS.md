# Thumbnails automáticas — Aleatory

## Comportamento
- Depois de renderizar cada vídeo, o workflow extrai três frames distribuídos ao longo do vídeo.
- O modelo multimodal `gemini-3.1-flash-image` recebe esses frames, o título e o contexto/descrição para identificar o assunto e criar uma imagem nova.
- O gerador aplica tipografia curta e identidade visual escura com destaque verde-limão.
- Shorts: 720×1280 (9:16). Vídeos longos: 1280×720 (16:9).
- A imagem gerada é anexada à mesma GitHub Release do MP4.
- Sem a chave, a produção continua com uma thumbnail de contingência extraída do vídeo. Nesse caso, a capa NÃO é uma imagem original gerada por IA.

## Ativação da geração original
1. No GitHub, abra o repositório **Settings → Secrets and variables → Actions → New repository secret**.
2. Crie o secret com o nome `GEMINI_API_KEY` e adicione uma chave válida do Gemini API.
3. Opcionalmente, em **Settings → Secrets and variables → Actions → Variables**, crie `GEMINI_IMAGE_MODEL` para substituir o modelo padrão `gemini-3.1-flash-image`.
4. Nunca coloque a chave no código, em arquivos do repositório ou no chat.

## Custos e limites
A geração de imagens por API pode consumir cota e, dependendo da conta/projeto e do nível de uso, gerar cobrança. Antes de habilitar, confira cota e preços oficiais com um responsável. O repositório não presume que a API seja gratuita.

## Publicação
A Release passa a conter o MP4 e o arquivo de thumbnail. Isso não prova que o Zapier/YouTube aplicou a imagem como capa. A integração de postagem precisa ler o asset `thumbnail.jpg` (longos) ou `<slug>-thumbnail.jpg` (Shorts) e chamar a operação de definição de thumbnail do YouTube após o upload. Até essa integração ser confirmada, o estado é: **imagem gerada/anexada**, não **thumbnail aplicada no YouTube**.

## Teste pendente
A geração precisa de uma execução real com `GEMINI_API_KEY` configurada para confirmar acesso ao modelo, resposta de imagem, recorte e qualidade final. Não declarar o fluxo ponta a ponta concluído antes de conferir uma Release e o YouTube.
