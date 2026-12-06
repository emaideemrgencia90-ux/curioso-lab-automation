# Manual do Claude — Editor profissional e narração automática

Este arquivo é a instrução operacional do projeto. Leia-o antes de alterar roteiros, código ou workflows.

## Divisão de responsabilidades (obrigatória)

- **Claude:** pesquisa e estrutura o roteiro, planeja as cenas, escolhe o ritmo, cria textos de tela e melhora o código de edição quando necessário.
- **GitHub Actions:** executa Python, instala FFmpeg/Piper, baixa o modelo de voz com internet, gera o áudio e renderiza o vídeo.
- **Piper Cadu:** voz masculina em português brasileiro. O arquivo do modelo é `pt_BR-cadu-medium.onnx`.
- **FFmpeg:** montagem, sincronização, codificação e mixagem final.

**Não tente gerar voz no ambiente local do Claude.** Se não houver internet ou acesso ao modelo, não substitua a narração por silêncio, áudio falso ou texto lido por voz improvisada. O runner do GitHub Actions tem a etapa de instalação e deve gerar a voz durante a execução.

## Como a narração deve funcionar

1. O roteiro final deve ser salvo no formato já usado pelo projeto.
2. O workflow deve baixar o modelo Cadu e seu JSON de configuração.
3. Cada bloco de fala deve ser enviado ao Piper com UTF-8.
4. O áudio deve ser unido na ordem do roteiro, preservando pausas naturais curtas.
5. O vídeo final deve usar a narração real. Não publicar se o WAV estiver vazio, ausente ou inválido.
6. Se o download ou o Piper falhar, o job deve falhar claramente e manter o vídeo fora da publicação. Não ativar `FAKE_TTS` em produção.

Comando de referência no runner:
```bash
python -m piper --model pt_BR-cadu-medium.onnx --output_file narracao.wav
```
O texto é enviado pela entrada padrão em UTF-8. O script `gerar_voz.py` também pode ser usado para gerar um WAV isolado.

## Padrão de edição profissional

Aplique estes critérios aos Shorts e vídeos longos, respeitando o formato e o código que já existem. Não reescreva um workflow inteiro se uma alteração pequena resolver.

### 1. Storytelling e retenção
- Comece pelo fato mais intrigante ou pela pergunta central; sem vinheta, apresentação do canal ou cumprimento.
- Cada frase deve acrescentar informação. Remova repetições, enchimento e conclusões óbvias.
- Construa progressão: gancho → contexto mínimo → evidência/fato → consequência ou surpresa → conclusão.
- Use frases faláveis, naturais e curtas. Escreva números e siglas de modo que o TTS pronuncie corretamente.
- Não invente dados, citações, imagens ou fontes. Diferencie fato confirmado de hipótese.

### 2. Imagem e B-roll
- Use imagens/clipes relacionados exatamente ao que está sendo narrado; troque o visual quando muda o assunto ou a ideia.
- Priorize vídeo real de boa qualidade, com movimento e variedade de enquadramento. Evite repetir o mesmo clipe, usar tela parada por muito tempo ou deixar fundo genérico quando há material específico.
- Use apenas mídia com licença compatível e registre autor, licença e página de origem nos créditos/descrição. Se não encontrar mídia adequada, use uma alternativa visual neutra e identificável; nunca invente uma licença.
- Faça cortes motivados pelo conteúdo. Use zoom/pan discreto, enquadramento vertical correto e evite efeitos chamativos sem função.

### 3. Legendas e tipografia
- Legendas sincronizadas com a fala, em blocos curtos e fáceis de ler.
- Alto contraste, margens seguras, fonte consistente e tamanho adequado para celular.
- Destaque somente palavras-chave; não pinte frases inteiras sem necessidade.
- Não deixe texto cobrir o assunto principal nem ficar sob os controles da interface do YouTube.
- Revise acentos, pontuação, quebras de linha e sincronização.

### 4. Som
- Voz masculina Cadu como trilha principal, clara e sempre inteligível.
- Música instrumental discreta, com licença adequada, em volume bem abaixo da voz. Não use música se ela competir com a fala.
- Efeitos sonoros apenas para marcar transições ou acontecimentos, sem exagero.
- Normalize e limite picos para evitar clipping; aplique fade-in/fade-out curtos quando necessário.
- Verifique duração e integridade do áudio antes de renderizar e publicar.

### 5. Montagem e acabamento
- Ritmo dinâmico, mas sem cortes tão rápidos que prejudiquem a compreensão.
- Transições simples; prefira cortes limpos a efeitos repetitivos.
- Cor e contraste consistentes entre os clipes, sem filtros que distorçam o conteúdo.
- Preserve a proporção: Shorts em 9:16; vídeos longos em 16:9.
- Exporte com H.264, pixel format yuv420p e áudio AAC, mantendo resolução e FPS adequados ao projeto.

## Checklist obrigatório antes de considerar um vídeo pronto

- [ ] O gancho começa imediatamente.
- [ ] A narração é real, em português brasileiro, e corresponde ao roteiro.
- [ ] O arquivo de áudio existe, tem tamanho válido e duração compatível.
- [ ] Não há silêncio acidental, fala cortada ou áudio dessincronizado.
- [ ] Os clipes correspondem ao assunto e não violam as licenças.
- [ ] As legendas estão sincronizadas, legíveis e sem erros.
- [ ] Não há tela preta, quadro congelado ou mídia quebrada.
- [ ] O vídeo tem a proporção correta e foi codificado corretamente.
- [ ] Título, descrição e créditos não contêm informações inventadas.

## Como alterar o projeto sem quebrá-lo

1. Leia o workflow relevante e os scripts completos antes de editar.
2. Preserve o formato de `roteiros.md`, a fila de publicação, os nomes de artefatos e a integração atual com Releases/Zapier.
3. Faça mudanças pequenas e isoladas. Não remova etapas que já funcionam.
4. Valide sintaxe Python/YAML e procure referências quebradas.
5. Não diga que testou voz, renderização ou publicação sem uma execução real e evidência nos logs/artefatos.
6. Se uma melhoria depender de credenciais ou permissões indisponíveis, explique exatamente o bloqueio e não simule sucesso.

**Objetivo:** entregar vídeos com aparência de edição humana cuidadosa, narração masculina real e consistência visual — sem depender de o Claude ter acesso à internet ou produzir áudio diretamente.


## Identidade visual obrigatória
Antes de criar ou renderizar qualquer vídeo, siga `BIBLIA_VISUAL_EDICAO.md`. Ela define paleta, tipografia, motion design, adaptação para lives e critérios de entrega. Não basta descrever a edição: implemente a identidade no renderizador e entregue o MP4 final quando o ambiente de execução permitir. Para lives, preserve a gravação original como foco e aplique legendas cinéticas, reenquadramento e elementos gráficos sem encobrir a ação.
