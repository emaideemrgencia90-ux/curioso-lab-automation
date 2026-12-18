# MEMÓRIA CENTRAL — CANAL ALEATORY

> Documento de continuidade do projeto. Atualizar sempre que uma decisão mudar ou uma tarefa for concluída.
> Última atualização: 14/12/2026.
> Regra: separar fatos confirmados, decisões atuais, planos e itens não testados. Nunca registrar intenção como execução.

## 1. Identidade
- Nome atual: **Aleatory**.
- Tema: fatos, curiosidades e assuntos em alta ligados à Terra, ciência, natureza, geografia e fenômenos interessantes.
- Não limitar o canal ao espaço nem concentrar o conteúdo em geopolítica.
- Nomes anteriores: “Fatos e Curiosidades” e “Curioso Lab” (histórico; não são o nome atual).
- Em 14/12/2026, o usuário informou 21 inscritos. É um registro daquela data, não um número atual garantido.

## 2. Direção editorial
Priorizar curiosidades reais sobre a Terra, ciência simples, lugares extremos, clima, geologia, oceanos, atmosfera e fenômenos naturais. Assuntos atuais podem entrar quando forem relevantes e verificáveis.
Evitar sensacionalismo, informações não verificadas, foco exclusivo no Universo ou conteúdo predominantemente geopolítico.

## 3. Identidade visual e edição

### Shorts
- Incluir clipes/imagens reais relevantes sempre que possível.
- Edição profissional, dinâmica e orientada à retenção.
- Legendas sincronizadas com a narração; destacar palavras importantes.
- Visual neutro/discreto, sem excesso de cores ou aparência genérica de vídeo automático.
- Não incluir @handles de outros criadores.
- Evitar template básico de editor.

### Vídeos longos
- Referência enviada em 14/12/2026: arquivo 1000005800.mp4.
- Estética: escura/cinematográfica, imagens em tela cheia, cortes dinâmicos, legendas grandes em caixa alta, texto branco com palavras-chave amarelas, tipografia condensada e animação de texto.
- Adaptar para 16:9 horizontal. Não esticar vídeo vertical.
- Usar clipes reais relevantes e manter boa legibilidade.
- Referência é direção visual, não permissão para copiar material protegido.

### Narração
- Preferência por voz masculina, natural/humana e consistente.
- Referências mencionadas: Piper/Cadu.
- O usuário já enviou amostras de voz em conversas anteriores. Localizar os arquivos originais antes de presumir que estão disponíveis.
- Evitar mudanças perceptíveis de voz no mesmo vídeo.

## 4. Frequência e distribuição
### Plano mais recente
- Shorts: **5 por dia**, às **09:00, 12:00, 15:00, 18:00 e 21:00**, horário de Brasília. Workflow atualizado em 17/12/2026; execução ainda não validada.
- Vídeos longos: **1 por dia**, com duração-alvo de aproximadamente **15 minutos**, agendado às **19:30**, horário de Brasília. Workflow atualizado em 17/12/2026; a geração/publicação automática ainda precisa ser validada.
- Os horários foram escolhidos como ponto de partida com base em estudos agregados de 2026; não são dados específicos da audiência do Aleatory. Confirmar no relatório "Quando seus espectadores estão no YouTube" do YouTube Studio quando houver dados suficientes.
- Interesse em publicar também no TikTok, reaproveitando o fluxo se a integração estiver disponível e autorizada.
- Não afirmar que TikTok está conectado ou publicando sem verificação.

### Histórico de planos
- Já houve plano de 1 Short diário às 12:00.
- Também houve plano de 3 Shorts por semana e 1 vídeo longo por semana.
- Esses planos antigos não substituem a meta mais recente de 2 Shorts por dia.

## 5. Automação e infraestrutura
- Repositório: https://github.com/emaideemrgencia90-ux/curioso-lab-automation
- O repositório contém automações de geração/publicação via GitHub Actions.
- Objetivo: gerar e publicar com o mínimo possível de intervenção manual.
- Preferência por soluções gratuitas e evitar APIs/serviços pagos quando possível.
- Em 11/12/2026, o usuário disse que produção e postagem de Shorts estavam tranquilas. Isso não comprova que todos os cenários de falha foram eliminados.
- O usuário quer correções e testes sem comprometer o fluxo de Shorts.
- TikTok é uma integração desejada, não presumir que já esteja configurada.

### Regras operacionais
1. Ler o arquivo atual no GitHub antes de editar.
2. Não quebrar workflows de Shorts ao corrigir vídeos longos.
3. Fazer mudanças pequenas e documentadas.
4. Executar teste real após cada mudança, quando houver mecanismo disponível.
5. Conferir logs e artefato de vídeo.
6. Só declarar resolvido após validar uma execução completa.
7. Não afirmar que publicou, gerou, conectou ou testou sem confirmação da ferramenta.
8. Registrar commit, arquivo, resultado e pendências.

## 6. Estado dos vídeos longos — 14/12/2026

### Falha observada
- A última execução consultada falhou porque não encontrou clipe licenciado para a busca de Júpiter.
- Isso interrompeu a produção.
- É diferente de um HTTP 429 mencionado em uma execução mais antiga. Não confundir os incidentes.

### Alteração realizada
- Arquivo: .github/workflows/gerar-video-longo-do-mes.yml
- Commit: a9aa9d9071770e9f8c6bfdfae53f12a5e9239407
- Mensagem: Aplica identidade visual cinematográfica aos vídeos longos
- Mudança: overlay com faixa escura translúcida, texto maior centralizado, destaque branco/amarelo, sombra/contorno e breve fade-in.
- Link: https://github.com/emaideemrgencia90-ux/curioso-lab-automation/commit/a9aa9d9071770e9f8c6bfdfae53f12a5e9239407

### Validação
- A alteração visual foi salva.
- **Ainda não foi validada por uma geração completa após o commit.**
- Portanto, a automação de vídeos longos não deve ser declarada totalmente corrigida.
- Próxima prioridade: tornar a busca de clipes mais resiliente, com consultas/fontes alternativas e tratamento controlado quando um clipe específico não estiver disponível; depois gerar e inspecionar um vídeo completo.
- Não usar material sem licença adequada; registrar fontes/licenças quando possível.

## 7. Conteúdo e desempenho
- O usuário observou que curiosidades/assuntos sobre a Terra performavam melhor que Roblox no canal antigo.
- Catálogo observado em capturas de 13/12/2026 incluía:
  - Por que existem estações do ano?
  - Existe um continente escondido sob o gelo?
  - Como surgem as auroras?
  - A Terra não é uma esfera perfeita.
  - O lugar mais seco do planeta.
  - Por que o céu fica vermelho no pôr do sol?
  - A Lua está fugindo da Terra.
- São exemplos observados, não lista completa nem confirmação de desempenho individual.
- Acompanhar inscritos e métricas reais, sem previsões exageradas.

## 8. Objetivos
- Crescimento consistente.
- Melhorar retenção, qualidade visual e narração.
- Manter Shorts confiáveis.
- Corrigir e validar vídeos longos com clipes reais.
- Avaliar TikTok sem presumir integração.
- Reduzir trabalho manual do usuário.

## 9. Como retomar
1. Ler este documento.
2. Verificar o estado atual do GitHub; este arquivo pode estar desatualizado.
3. Separar concluído, em andamento, planejado e não testado.
4. Retomar vídeos longos pela busca resiliente de clipes e validação do commit visual.
5. Preservar o fluxo de Shorts.
6. Atualizar este documento com data, commit e resultado real após alterações.
7. Se houver conflito, seguir a instrução mais recente do usuário e atualizar o registro.

## 10. Registro
| Data | Alteração | Estado |
|---|---|---|
| 14/12/2026 | Criada memória central do Aleatory | Criado |
| 14/12/2026 | Shorts alterados para 12h e 19h; longos para sexta 12h e domingo 10h | Workflows atualizados; execução agendada ainda não validada |
| 14/12/2026 | Estilo visual dos vídeos longos atualizado no workflow | Commit feito; geração completa ainda não validada |
| 14/12/2026 | Falha de busca de clipe para Júpiter identificada | Correção pendente |
## 11. Manual mestre do Claude — 14/12/2026
- Criado `CLAUDE_AUTOMACAO_CANAL.md` como manual operacional completo para pesquisa, roteiro, produção, edição, voz, licenças, filas, agendamento, publicação, segurança e testes.
- O arquivo `CLAUDE.md` foi simplificado para funcionar como ponto de entrada e mandar o Claude ler o manual mestre, a memória central e os guias visuais/técnicos.
- Manual: https://github.com/emaideemrgencia90-ux/curioso-lab-automation/blob/main/CLAUDE_AUTOMACAO_CANAL.md
- Commit do manual: d1a209ada0fb50d2b19f1cee80461f2c5bcbb106
- Commit do ponto de entrada: c04b02090d820c4def611865ad5eff05841370aa
- O manual diferencia Release criada de publicação confirmada no YouTube. Também registra como pendências a auditoria do Zapier para vídeos longos, validação completa do renderizador longo e integração TikTok não confirmada.

## 12. Correção técnica do renderizador longo — 16/12/2026
- Commit: 01959c670636c1847714dedffedaa400c6b2c853.
- Arquivo alterado: `.github/workflows/gerar-video-longo-do-mes.yml`.
- A busca de clipes agora tem fallback por cena: quando não encontra mídia licenciada, cria uma ilustração gráfica animada e identifica isso nos créditos, em vez de cancelar todo o vídeo. Não apresenta ilustração como filmagem real.
- A trilha musical passou a ser gerada em blocos de 10 segundos para reduzir o pico de memória em vídeos longos.
- Limite do job aumentado de 90 para 180 minutos.
- **Ainda não validado por execução completa.** A fila embutida no workflow contém roteiros muito curtos (aprox. 167–258 palavras por assunto), incompatíveis com a meta atual de 15–20 minutos (aprox. 1.900–2.500 palavras). Esse bloqueio editorial precisa ser corrigido antes de uma geração completa passar pela validação de duração.
- Não declarar produção longa concluída até expandir os roteiros, executar o workflow e inspecionar o MP4 final.

## 13. Proteção editorial do renderizador longo — 16/12/2026
- Commit: d81229257c22c87c8e4d9a7b02dadc5e315e4734.
- Arquivo: `.github/workflows/gerar-video-longo-do-mes.yml`.
- Removido o fallback que transformava cenas sem clipe em ilustrações. A regra atual exige filmagens reais licenciadas; se uma cena não tiver mídia adequada, a execução falha e não cria o release público.
- Adicionadas buscas alternativas para oceanos/vida marinha e corpo humano/biologia, além das alternativas já existentes.
- Incluída pré-validação do roteiro antes de baixar clipes ou sintetizar a narração: exige 1.900–2.500 palavras para a meta de 15–20 minutos. Não permite preencher duração com silêncio ou repetição.
- Diagnóstico confirmado: `roteiros-longos.json` contém atualmente 554 palavras (oceano profundo), 606 (campo magnético) e 611 (El Niño). Além disso, o workflow ainda contém uma fila antiga com roteiros muito menores e não consome esse JSON. Portanto, a nova validação vai bloquear a produção até que a fila seja ligada a roteiros completos e adequados.
- **Estado: proteção contra publicação inadequada corrigida; produção de vídeos longos ainda não concluída.** Não foi disparada uma execução, pois o fluxo cria um release público. Nenhum MP4 completo foi validado.
- Próxima tarefa: substituir a fila antiga por roteiros originais completos de 1.900–2.500 palavras, integrar esses roteiros ao renderizador com cenas e consultas de filmagens alinhadas, validar sintaxe e então fazer um teste controlado sem publicação pública.

## 14. Revisão ampliada da produção de vídeos longos — 16/12/2026
- Correções no workflow principal `.github/workflows/gerar-video-longo-do-mes.yml`:
  - Serializa execuções concorrentes para impedir que dois jobs escolham o mesmo próximo roteiro e tentem criar o mesmo release.
  - Faz primeiro toda a narração e mede a duração real; só depois baixa filmagens e renderiza. Roteiros fora de 15–20 minutos são bloqueados antes da etapa pesada de vídeo.
  - A fila vazia agora encerra sem tentar validar um MP4 inexistente; validação e release só rodam quando a etapa informa `produced=true`.
  - Roteiro curto ou fila esgotada gera um resumo explícito no GitHub Actions e não publica nada.
  - Corrigida a escrita das saídas e do resumo do job.
- Commits recentes: `6ccd6ad` (pré-validação em duas etapas, concorrência e tratamento de fila), `daa1244` (saída do job), `b952a0c` (bloqueio editorial sem falha falsa), `1323aaa` (resumo do job).
- Workflows antigos `.github/workflows/longo.yml` e `.github/workflows/universo-completo.yml` foram identificados como LEGADO no nome e nos comentários. Eles usam fundo simples/gradiente e não garantem o padrão de filmagens reais nem 15–20 minutos; não são a produção principal.
- Bloqueio restante confirmado: a fila principal ainda usa roteiros inline curtos (cerca de 167–258 palavras nos itens não publicados), enquanto `roteiros-longos.json` tem 554–611 palavras e pertence ao fluxo legado. Nenhum dos conjuntos atende à meta de 15–20 minutos. O workflow principal agora não tenta renderizar nem publicar esses roteiros curtos.
- **Estado real:** estabilidade do fluxo, concorrência, tratamento de fila vazia e validação antecipada corrigidos no código; conteúdo longo ainda precisa ser escrito/integrado. Não foi executada renderização completa nem inspecionado MP4 após essas mudanças. Não declarar produção concluída até validar um vídeo real.

## 15. Reconstrução da fila de vídeos longos e correções adicionais — 16/12/2026
- Roteiros longos completos adicionados a `roteiros-longos.json`:
  - `oceano`: 2.539 palavras no texto principal.
  - `campo-magnetico`: 2.354 palavras.
  - `el-nino`: 2.341 palavras.
  - Com chamada e encerramento, os três permanecem dentro da faixa editorial de 1.800–2.600 palavras.
- O workflow principal agora lê `roteiros-longos.json` por meio de `carregar_assuntos()`, divide o conteúdo em cenas e associa consultas visuais por tema. A fila deixa de depender dos roteiros curtos hardcoded no YAML.
- Corrigido um erro importante no FFmpeg concat: a lista agora aponta para `tmp/cN.mp4`, que é onde os segmentos são realmente gravados.
- Corrigido o mapeamento visual para distribuir as consultas ao longo de todas as cenas, em vez de repetir apenas a última consulta depois do sétimo segmento.
- Adicionadas buscas alternativas de filmagens para campo magnético/auroras e El Niño/Pacífico.
- Adicionado `actions/checkout@v4`: sem checkout, o runner não teria o arquivo JSON disponível no diretório de trabalho.
- A fila agora pula roteiros fora da faixa de palavras e escolhe o próximo roteiro elegível; a duração real da narração ainda é medida antes do render e precisa ficar entre 15 e 20 minutos.
- Criado `.github/workflows/validar-video-longo.yml` para validar JSON, faixa de palavras, YAML e sintaxe Python embutida antes de considerar alterações válidas.
- Commits relevantes desta etapa: `cced77c` (oceano), `fc874fe` (campo magnético), `df58c6d` (El Niño), `30ecdfc` (concat e distribuição visual), `b4743bc` (integração JSON), `c34e22c` (checkout), `6d90b2d` (buscas alternativas), `a5016fa` e `98bf629` (fila e saídas), `22a1d79` e `6cceff2` (validador).
- **Estado real:** conteúdo dos três roteiros e integração do JSON concluídos no repositório; correções técnicas adicionais registradas. Ainda não há evidência de execução do novo validador nem de renderização completa/MP4 inspecionado. A busca de filmagens pode bloquear uma execução se o Wikimedia Commons não tiver clipes adequados com licença compatível; o workflow deve falhar sem publicar um vídeo incompleto.

## 16. Validação CI e render de teste — 16/12/2026
- Commit de teste: `81885be011e190a191d9ab37b540e4fe525c9052`.
- Execução do validador: run `49752001165`, concluída com sucesso. Logs confirmam: oceano 2.565 palavras; campo magnético 2.380; El Niño 2.367; YAML válido; JSON válido; sintaxe Python do renderizador compilada.
- Execução de renderização sem publicação: run `49752001124`, iniciada por push. O evento push não satisfaz a condição de publicação; o MP4, se validado, será salvo como artefato privado por sete dias. No momento deste registro, a etapa de renderização ainda está em andamento; ainda não há MP4 validado.
- Página da execução: https://github.com/emaideemrgencia90-ux/curioso-lab-automation/actions/runs/49752001124
- A validação CI não substitui a revisão visual do vídeo final. Só marcar a produção como concluída após o render terminar, o MP4 passar no ffprobe (áudio, vídeo, 1920x1080 e 15–20 min) e o artefato ser inspecionado.

## 17. Diagnóstico do primeiro render e correção da busca visual — 16/12/2026
- O primeiro teste de renderização (run `49752001124`) passou pela instalação e geração/medição da narração, mas falhou ao buscar a quarta filmagem de campo magnético.
- Causa identificada nos logs: o Wikimedia Commons retornou um arquivo sobre fusão de estrelas de nêutrons para a busca de campo magnético; o filtro antigo aceitava resultados apenas por licença/MIME, sem conferir relevância do título. Depois, a busca não encontrou clipe para "Earth core science animation".
- Correções no workflow (commit `860e42d`):
  - Adicionado filtro de relevância por assunto, rejeitando resultados obviamente fora de contexto (por exemplo, fusão de estrelas de nêutrons ou magnetosfera de Marte para cenas da Terra).
  - Ampliadas alternativas de busca para auroras, magnetosfera terrestre, núcleo da Terra, El Niño e oceano.
  - Corrigido o reconhecimento do release antigo `short-long-02` como `campo-magnetico`, evitando repetir um vídeo já existente.
  - Lista do FFmpeg agora usa caminhos absolutos dos segmentos.
  - Thumbnail agora é extraída de um frame real do MP4 final, não apenas do overlay transparente.
- O validador CI atualizado (run `49752574158`) concluiu com sucesso após essas mudanças.
- Segundo teste de renderização sem publicação: run `49752552987`. No momento deste registro, a renderização ainda está em andamento; aguardar resultado e inspecionar logs/artefato.


## 18. Nova frequência diária — 17/12/2026
- Decisão do usuário: 5 Shorts por dia e 1 vídeo longo de aproximadamente 15 minutos por dia.
- Shorts: 09:00, 12:00, 15:00, 18:00 e 21:00 (Brasília). Commit `fbb6ecd77a405e7d47d2c0eee633ad445ad62fe2`.
- Vídeo longo: diariamente às 19:30 (Brasília), com validação de duração entre 15 e 16 minutos. Commit `c3151b1282ed27e3b1fc3d5cc28dc0a01a387436`.
- Os workflows não cancelam mais execuções em andamento quando outra execução da mesma fila é iniciada.
- Estado: alterações de cron e limites registradas no GitHub; execução diária, capacidade do runner e publicação nas plataformas ainda não foram comprovadas. A fila de roteiros longos deve continuar fornecendo material elegível e licenciado.

- Em 17/12/2026, horário do vídeo longo alterado para 19:30 (Brasília), cron UTC `30 22 * * *`.

## 19. Thumbnails automáticas por análise multimodal — 18/12/2026
- Criado `gerar_thumbnail.py`: extrai três frames distribuídos do vídeo e envia frames + título/contexto ao modelo `gemini-3.1-flash-image), que deve gerar uma imagem original relacionada ao assunto; o script aplica título curto e identidade escura com destaque verde-limão.
- Shorts: workflow `.github/workflows/gerar-short-do-dia.yml` gera uma thumbnail por MP4 e anexa `thumbnail.jpg` à Release junto com `video.mp4`.
- Longos: workflow `.github/workflows/gerar-video-longo-do-mes.yml` substitui a thumbnail de frame pela imagem gerada e anexa `thumbnail.jpg` à Release.
- Criado `THUMBNAILS_AUTOMATICAS.md` com instruções de configuração.
- Secret necessário: `GEMINI_API_KEY` em Settings → Secrets and variables → Actions. Variável opcional: `GEMINI_IMAGE_MODEL`.
- Sem o secret, os workflows mantêm a produção e usam a thumbnail de contingência extraída do vídeo; nesse caso, não há geração original por IA.
- Commits desta implementação: `e5b89f4` (gerador), `3e3928c` (integração inicial Shorts), `1dd9951` (integração inicial longos), `094c450` (fallback Shorts), `76ac9c2` (fallback longos), `df307e9` (limpeza do script), `e368c7b` (documentação), `4eef4cc` e `2fd5517` (correção das expressões de secrets).
- **Estado:** código integrado ao GitHub, mas ainda não testado por execução real com chave configurada. A Release receber a imagem não comprova que o Zapier/YouTube aplicou a thumbnail; essa etapa externa ainda precisa ser confirmada. Não declarar a automação ponta a ponta concluída.
