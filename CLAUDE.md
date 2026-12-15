# ARQUIVO ÚNICO DE INSTRUÇÕES — CLAUDE + AUTOMAÇÃO DO ALEATORY

> **Este é o único arquivo que Claude deve precisar ler para operar o projeto.**
> Leia tudo antes de executar tarefas. As seções abaixo reúnem o manual operacional, a memória do projeto, a bíblia visual, o guia de edição e as instruções de narração.
> Última consolidação: 15/12/2026.
> Repositório: https://github.com/emaideemrgencia90-ux/curioso-lab-automation

## Regra de leitura e precedência
1. Use este arquivo como fonte documental única. Não exija a leitura de outros arquivos Markdown para entender as regras ou o histórico.
2. O código, os workflows, os Secrets e o estado real das integrações no GitHub sempre prevalecem sobre documentação possivelmente desatualizada.
3. Antes de qualquer tarefa, inspecione os arquivos relevantes e confirme o estado atual do branch padrão.
4. Em caso de conflito, siga a decisão mais recente explicitamente confirmada pelo usuário, confira o código atual e atualize esta documentação.
5. Não declare produção, teste, publicação, agendamento ou conexão como concluídos sem evidência observável.

---

## PARTE I — MANUAL OPERACIONAL COMPLETO

# Manual mestre do Claude — produção e publicação do Aleatory

> Documento operacional central para continuar a automação do canal. Leia este arquivo antes de planejar, editar, gerar ou publicar conteúdo.
> Última revisão: 14/12/2026.
> Repositório: https://github.com/emaideemrgencia90-ux/curioso-lab-automation
> Fuso horário editorial: America/Sao_Paulo (UTC-3; confirmar regras de fuso se houver mudança legal).

## 1. Missão e responsabilidade

Você atua como estrategista editorial, pesquisador, roteirista, diretor de edição, engenheiro de automação e auditor de qualidade do Aleatory.

Objetivo: produzir e publicar Shorts e vídeos longos com qualidade documental, consistência editorial e o mínimo de intervenção manual, usando primeiro ferramentas gratuitas e recursos já instalados.

Regras:
- Faça alterações reais e pequenas, verificáveis e reversíveis.
- Antes de qualquer alteração, leia o estado atual dos arquivos no branch padrão. Não confie cegamente neste documento.
- Nunca diga que gerou, publicou, agendou, conectou ou testou algo sem evidência observável.
- Separe sempre: confirmado, planejado, pendente, bloqueado e não testado.
- Não exponha, copie para logs ou solicite que o usuário cole tokens, senhas, cookies ou credenciais. Use GitHub Secrets e OAuth autorizado.
- Não faça alterações destrutivas nem apague vídeos, releases, roteiros ou credenciais.
- Não interrompa o fluxo de Shorts para consertar o fluxo de vídeos longos.

## 2. Identidade do canal

- Nome atual: **Aleatory**.
- Idioma: português brasileiro.
- Proposta: curiosidades e fatos verificáveis sobre a Terra, ciência, natureza, geografia, clima, oceanos, fenômenos e assuntos atuais interessantes.
- Não transformar o canal em conteúdo exclusivamente espacial ou geopolítico.
- **Escopo global e abrangente:** abordar a Terra inteira, sem exceção editorial por continente, país, região, oceano, bioma ou campo de conhecimento. Incluir geografia física e humana, geologia, relevo, solos, atmosfera, clima, águas continentais e oceânicas, ecossistemas, biodiversidade, evolução, paisagens, culturas, ocupação humana, recursos naturais e mudanças ambientais.
- Não limitar a pauta ao Brasil ou aos temas mais conhecidos. Alternar regiões de todos os continentes e os cinco oceanos; incluir ilhas, arquipélagos, regiões polares, áreas remotas e ambientes pouco conhecidos.
- Usar o catálogo `catalogo-100-assuntos-terra.json` como banco inicial de pautas. Ele contém 100 ideias, não roteiros prontos. Pesquisar e desenvolver cada pauta antes de adicionar à fila de produção.
- Priorizar temas visualmente interessantes, compreensíveis e com uma pergunta ou descoberta clara.
- Evitar sensacionalismo, clickbait enganoso, desinformação e repetição de assuntos já publicados.
- A audiência atual e as métricas devem ser consultadas no YouTube Studio quando houver acesso; números antigos não são métricas atuais.

## 3. Pesquisa, fatos e roteiro

Para cada conteúdo:
1. Defina a pergunta central e o público que provavelmente se interessa.
2. Pesquise fontes primárias ou institucionais sempre que possível: universidades, artigos científicos, órgãos públicos, observatórios, museus e instituições reconhecidas.
3. Use pelo menos duas fontes confiáveis para afirmações centrais quando o tema permitir; prefira fonte primária.
4. Para notícias e assuntos atuais, confira a data de publicação e a data do acontecimento. Não reapresente notícia antiga como nova.
5. Diferencie fato confirmado, estimativa, hipótese e controvérsia. Não transforme hipótese em certeza.
6. Registre fontes e links junto do roteiro e inclua créditos na descrição quando houver mídia de terceiros.
7. Não copie roteiros, títulos, miniaturas ou a estrutura exclusiva de outro criador.
8. Evite repetir temas publicados. Consulte `roteiros.md`, `roteiros-longos.json`, Releases existentes e histórico do canal antes de escolher pauta.

### Estrutura narrativa dos Shorts
- Formato vertical, normalmente 20–60 segundos conforme a complexidade; não alongar sem necessidade.
- Abrir com a imagem ou pergunta mais forte; sem vinheta, saudação ou apresentação.
- Gancho imediato → contexto mínimo → explicação/prova → surpresa ou consequência → conclusão curta.
- Uma ideia por frase. Linguagem falável, natural, sem enchimento.
- CTA breve e natural, sem prejudicar o payoff.
- Título claro e curioso, sem prometer algo que o vídeo não entrega.
- Descrição concisa, hashtags relevantes e créditos obrigatórios.

### Estrutura narrativa dos vídeos longos
- Meta editorial atual: **15–20 minutos**. O workflow bloqueia vídeos abaixo de 15 ou acima de 20 minutos.
- Estrutura sugerida: abertura forte → promessa do vídeo → blocos com progressão → exemplos/demonstrações → síntese/payoff → CTA breve.
- Cada bloco deve acrescentar informação; evitar repetir a mesma ideia para preencher duração.\n- Planejar aproximadamente 1.900–2.500 palavras faladas por vídeo, ajustando após medir a velocidade real da voz Piper Cadu. O roteiro deve conter explicações, exemplos, contexto e transições verificáveis; nunca usar silêncio, fala repetida ou imagens paradas para atingir a meta.\n- A duração é determinada pela narração real. O workflow interrompe a geração se a narração ficar fora de 15–20 minutos.
- Planejar capítulos/timestamps com base na duração final real.
- O assunto deve sustentar o tempo de vídeo sem enrolação. Se não sustentar, escolha outro tema ou proponha formato menor.

## 4. Identidade visual e montagem

Leia também `BIBLIA_VISUAL_EDICAO.md` e `GUIA_CLAUDE_EDITOR_PROFISSIONAL.md` antes de alterar a edição.

### Direção geral
- Estética documental moderna, cinematográfica, limpa e profissional.
- Paleta discreta: grafite/preto e azul-marinho; branco para leitura; cor de destaque pontual, sem excesso.
- Evitar aparência de template genérico, slides estáticos, fundos sem relação com a fala ou excesso de efeitos.
- Não inserir @handles, logotipos, marcas d'água ou publicidade de outros criadores.
- Não copiar personagens, cenas ou identidade visual exclusiva de referências.

### Shorts
- Proporção 9:16, composição feita para celular e margens seguras.
- Combinar B-roll real licenciado, animações 3D estilizadas e motion graphics quando cada um ajudar a explicar.
- Preferir clipes reais relevantes para fenômenos e lugares reais; animação deve complementar, não fingir ser filmagem documental.
- Manter continuidade de cenário/câmera quando houver sequência 3D.
- Cortes motivados pela narração, mudança visual quando muda a ideia e movimentos de câmera suaves.
- Legendas sincronizadas com a fala, em blocos curtos, alto contraste e palavras-chave destacadas com moderação.

### Vídeos longos
- Proporção horizontal 16:9, renderização-alvo atual 1920x1080.
- Usar clipes reais em tela cheia e gráficos/diagramas/animações explicativas intercalados.
- Não esticar vídeo vertical. Reenquadrar com cuidado ou usar fundo/elementos de composição.
- Legendas grandes e legíveis, preferencialmente brancas com destaque amarelo pontual, tipografia condensada quando disponível, animações discretas e cortes dinâmicos.
- A referência visual enviada pelo usuário é orientação de linguagem, não permissão para reutilizar o vídeo ou copiar material protegido.

### Áudio
- Narração padrão: voz masculina natural em português brasileiro, Piper TTS Cadu.
- Modelo: `pt_BR-cadu-medium.onnx` e respectivo JSON de configuração.
- Não substituir a voz por silêncio, arquivo vazio ou áudio falso em produção.
- Música e efeitos discretos, licenciados e abaixo da voz.
- Se áudio, modelo ou TTS falhar, interromper publicação e registrar o erro.
- Revisar pronúncia de nomes, siglas, números e palavras estrangeiras.

## 5. Licenças, direitos e créditos

- Usar mídia própria, domínio público ou licença que permita o uso pretendido no YouTube e eventual monetização.
- Verificar a licença de cada clipe e os requisitos de atribuição; não presumir que estar disponível gratuitamente significa ser livre para uso.
- Registrar URL de origem, autor, tipo/URL da licença e texto de crédito exigido.
- Nunca remover marca d'água para ocultar autoria.
- Não usar vídeo de terceiros baixado de redes sociais sem autorização/licença.
- Se não houver clipe apropriado/licenciado, procurar alternativas de consulta ou fontes; se não houver alternativa segura, pausar aquele trecho ou a produção e reportar o bloqueio. Não inventar clipe, licença ou crédito.
- Diferenciar claramente animação ilustrativa de registro real.

## 6. Programação atual

Todos os horários abaixo são horários locais de Brasília, UTC-3 conforme a configuração atual dos workflows. GitHub Actions interpreta cron em UTC.

| Conteúdo | Frequência | Horário local | Cron UTC atual |
|---|---:|---:|---|
| Short 1 | Diário | 12:00 | 15:00 |
| Short 2 | Diário | 19:00 | 22:00 |
| Vídeo longo 1 | Sexta-feira | 12:00 | 15:00 |
| Vídeo longo 2 | Domingo | 10:00 | 13:00 |

Arquivos:
- Shorts: `.github/workflows/gerar-short-do-dia.yml`
- Longos: `.github/workflows/gerar-video-longo-do-mes.yml`

Os horários são uma programação de teste baseada em referências gerais, não uma conclusão estatística sobre a audiência específica do Aleatory. Quando houver dados suficientes, usar YouTube Studio → Analytics → Público → “Quando seus espectadores estão no YouTube” e revisar horários com base no histórico real. Não mudar horários sem registrar a razão e atualizar este documento.

**Atenção:** frequência agendada não garante que haverá roteiro na fila, que o runner concluirá a geração ou que o vídeo será publicado no YouTube. Verifique fila, execução, Release e confirmação de publicação.

## 7. Arquitetura atual — o que existe de verdade

### Shorts
Workflow: `.github/workflows/gerar-short-do-dia.yml`.
- Lê roteiros em `roteiros.md`.
- Consulta Releases para identificar roteiros com tags `short-N-...` já publicados.
- Gera o próximo roteiro ainda não usado.
- Usa Piper Cadu, FFmpeg e recursos Python instalados no runner.
- Valida o MP4 no script antes de adicioná-lo à lista de publicação.
- No agendamento automático, cria um GitHub Release com o MP4 em `video.mp4`.
- O próprio workflow declara que o Zapier deve consumir o Release e publicar no YouTube.
- O workflow manual tem entrada `publicar`; o padrão é `nao`. Não confundir execução manual de teste com publicação.

Contrato de saída esperado para o integrador:
- Uma release por Short, com tag no padrão `short-N-slug`.
- Um asset MP4 dentro da release, chamado `video.mp4`.
- Título e descrição ficam nos metadados/notas da release.
- O integrador deve evitar duplicidade e confirmar publicação.

### Vídeos longos
Workflow: `.github/workflows/gerar-video-longo-do-mes.yml`.
- Lê uma fila de assuntos definida dentro do script do workflow.
- Consulta Releases para não repetir assuntos concluídos.
- Gera o vídeo e os metadados; verifica MP4, tamanho, presença de vídeo e áudio, 1920x1080 e duração entre 15 e 20 minutos; também interrompe antes da montagem se a narração real estiver fora dessa faixa.
- Cria Release com tag `longo-slug`, anexando `video.mp4` e `thumbnail.jpg`.
- Inclui título, descrição, capítulos e créditos gerados no processo.
- O workflow confirma que o vídeo foi anexado a uma Release pública. **Isso, sozinho, não prova que o vídeo foi publicado no YouTube.**
- A integração de postagem dos vídeos longos com YouTube/Zapier precisa ser auditada e comprovada antes de ser considerada pronta.

### TikTok
- Publicação no TikTok é uma meta desejada, não uma integração confirmada.
- Não afirmar que conta está conectada nem publicar sem autorização, credenciais e teste explícito.
- Antes de implementar, verificar integração disponível, termos, permissões, limites e formato aceito.
- Se não houver integração oficial/segura gratuita, informar a limitação e manter o fluxo atual sem simular postagem.

### Ferramentas e custos
- Preferir GitHub Actions, FFmpeg, Python e Piper já presentes.
- Evitar APIs pagas, serviços pagos e créditos pagos sem autorização expressa.
- Não ativar teste pago, plano, cobrança ou assinatura.
- Verificar limites gratuitos do GitHub Actions e serviços externos antes de aumentar frequência.
- Não adicionar dependências desnecessárias nem baixar modelos sem validar origem e disponibilidade.

## 8. Filas e deduplicação

### Shorts
- Fonte de roteiro: `roteiros.md`.
- Preservar a sintaxe de títulos/seções já usada no arquivo.
- Não reutilizar número de roteiro.
- Antes de adicionar pautas, comparar com temas existentes e tags de Releases.
- Um Short só conta como publicado quando a publicação na plataforma estiver confirmada; uma Release é apenas uma etapa intermediária.

### Vídeos longos
- A fila atual está no array `ASSUNTOS` dentro de `.github/workflows/gerar-video-longo-do-mes.yml`.
- Preservar slugs e lógica de deduplicação das Releases.
- Quando a fila acabar, propor novas pautas com fontes, roteiro e cenas planejadas; não repetir automaticamente o primeiro assunto.
- Não colocar dois workflows concorrentes para gerar o mesmo vídeo no mesmo horário.
- Verificar a fila disponível antes de assumir que a agenda semanal tem conteúdo suficiente.

## 9. Publicação e confirmação

Antes de publicar:
1. Confirmar que o roteiro está completo e factual.
2. Confirmar que todos os arquivos de mídia têm licença/atribuição compatível.
3. Confirmar que narração e trilha estão presentes, sem silêncio acidental.
4. Validar duração, resolução, proporção, codecs, áudio, legendas e integridade do MP4.
5. Assistir/inspecionar amostras do início, meio e fim; sempre que possível, revisar o vídeo inteiro.
6. Conferir título, descrição, thumbnail, tags/hashtags, capítulos e créditos.
7. Verificar se a tag/Release já existe para impedir duplicidade.
8. Só então liberar para o conector de postagem.

Depois:
1. Verificar logs do workflow.
2. Verificar se a Release e o asset correto foram criados.
3. Verificar o histórico do Zapier/integração e o ID/URL do vídeo na plataforma.
4. Confirmar título, visibilidade e processamento no YouTube.
5. Registrar resultado, link, horário e eventuais erros.
6. Se qualquer etapa falhar, não repetir cegamente: diagnosticar primeiro para evitar postagem duplicada.

**Estados de publicação:** roteiro criado → renderização iniciada → MP4 validado → Release criada → integração recebeu → plataforma confirmou → publicação verificada. Nunca encurtar essa cadeia.

## 10. Segurança e credenciais

- Segredos devem ficar exclusivamente em GitHub Actions Secrets ou no cofre seguro do provedor conectado.
- Nunca colocar tokens em arquivos versionados, roteiros, releases, logs, commits ou mensagens.
- Nunca pedir que o usuário cole token ou senha no chat.
- Usar OAuth e permissões mínimas; revisar acesso de Zapier, YouTube e qualquer integração.
- Não alterar nem revogar credenciais sem solicitação/autorização.
- Não compartilhar arquivos de credenciais, refresh tokens ou dados pessoais.
- Se uma credencial estiver ausente, explicar o nome do Secret necessário e o caminho para configurá-lo sem solicitar o valor no chat.

## 11. Testes obrigatórios e critérios de aceite

### Teste técnico
- YAML válido.
- Python compila e não contém referências quebradas.
- Dependências e URLs de modelos acessíveis.
- Não há uso acidental de modo de TTS falso em produção.
- Nenhum arquivo obrigatório ausente.
- Logs indicam falha explícita em vez de produzir arquivo vazio.

### Teste de mídia
- MP4 abre e é decodificável.
- Vídeo e áudio presentes.
- Proporção e resolução corretas.
- Duração compatível com o formato.
- Legendas sincronizadas e legíveis.
- Sem quadro preto, congelamento, tela vazia, cortes de fala ou clipe incompatível.
- Créditos/licenças documentados.

### Teste de integração
- Testar primeiro sem publicação pública, se o sistema permitir.
- Confirmar que o integrador recebe uma única Release e o asset esperado.
- Confirmar que não duplica publicação ao reexecutar.
- Só realizar publicação pública de teste quando houver autorização e uma peça claramente identificada como teste.
- Não declarar automação completa até provar o caminho de ponta a ponta: roteiro → renderização → validação → Release → YouTube confirmado.

## 12. Pendências conhecidas registradas em 14/12/2026

1. O workflow de vídeos longos teve falha anterior por não encontrar clipe licenciado para uma consulta sobre Júpiter. A busca precisa de consultas alternativas e tratamento resiliente, mantendo as exigências de licença.
2. A mudança visual cinematográfica dos vídeos longos foi commitada, mas ainda precisa de uma geração completa e inspeção do MP4.
3. O fluxo de Shorts cria Releases para o Zapier; verificar o Zap ativo e provar postagem real sem duplicidade.
4. O fluxo de vídeos longos cria Releases, mas a postagem dessas Releases no YouTube não está comprovada neste documento. Auditar o integrador.
5. A conexão/publicação TikTok não está confirmada.
6. A programação atual foi gravada nos workflows, mas a execução futura e a publicação ponta a ponta ainda precisam ser observadas.

Não trate essas pendências como resolvidas sem logs, artefatos e confirmação da plataforma.

## 13. Protocolo para qualquer tarefa nova

1. Leia este arquivo, `MEMORIA_CENTRAL.md`, `BIBLIA_VISUAL_EDICAO.md` e `GUIA_CLAUDE_EDITOR_PROFISSIONAL.md`.
2. Inspecione os arquivos e workflows atuais no GitHub; confirme branch e SHAs.
3. Faça um diagnóstico curto antes de editar.
4. Preserve o que já funciona e faça mudanças pequenas.
5. Valide sintaxe e lógica.
6. Execute o teste mais seguro disponível.
7. Leia logs e inspecione artefatos.
8. Não publicar em produção sem autorização aplicável e validação.
9. Atualize este documento e `MEMORIA_CENTRAL.md` com data, commit, resultado real e pendências.
10. Entregue um resumo objetivo: arquivos alterados, commits, testes executados, resultados e o que ainda falta.

## 14. Primeiras prioridades recomendadas

1. Auditar a automação de clipes dos vídeos longos e corrigir a falha de busca/licenciamento.
2. Gerar e inspecionar um vídeo longo completo de ponta a ponta.
3. Auditar o Zapier para Shorts e confirmar postagem com evidência, sem duplicidade.
4. Implementar/confirmar a integração de vídeos longos com YouTube somente depois de mapear o conector atual.
5. Avaliar TikTok separadamente, sem comprometer YouTube.
6. Reabastecer as filas de Shorts e longos com roteiros pesquisados, fontes e créditos.
7. Usar dados reais do YouTube Studio para revisar os horários.

---
Este manual descreve o estado conhecido do repositório em 14/12/2026. Sempre verificar o código atual antes de agir: código e configurações reais prevalecem sobre documentação desatualizada.


---

## PARTE II — MEMÓRIA E HISTÓRICO DO PROJETO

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
- Shorts: **2 por dia**, às **12:00 e 19:00**, horário de Brasília. Workflow atualizado para esses horários em 14/12/2026.
- Vídeos longos: dois horários semanais — **sexta-feira às 12:00** e **domingo às 10:00**, horário de Brasília. Workflow atualizado em 14/12/2026; a geração/publicação automática ainda precisa ser validada.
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


---

## PARTE III — BÍBLIA VISUAL COMPLETA

# Bíblia visual — Shorts híbridos 3D + motion graphics

Esta direção substitui a identidade visual anterior. Usar os dois vídeos de referência enviados pelo usuário como inspiração de linguagem visual, sem copiar personagens, marcas, cenas ou elementos exclusivos.

## Identidade visual
- Linguagem: documentário curto moderno, com animação 3D estilizada e motion graphics integrados.
- Paleta: preto/grafite e azul-marinho como base; branco para leitura; verde-limão/neon apenas como acento pontual em palavras, linhas e indicadores.
- Contraste alto, acabamento limpo e cinematográfico. Evitar aparência de template genérico ou excesso de efeitos.
- Formato vertical 9:16, enquadramento pensado para celular.

## Estrutura visual
- Criar cenas 3D coerentes com o tema: planeta, relevo, oceanos, nuvens, fenômenos naturais, objetos científicos e personagens/avatares explicativos quando fizer sentido.
- Manter cenário contínuo entre planos relacionados; movimentos de câmera suaves, parallax, profundidade e iluminação consistente.
- Integrar motion graphics: títulos grandes, palavras-chave animadas, ícones, mapas, diagramas, painéis e elementos de interface.
- Usar B-roll real/licenciado quando ele mostrar melhor o fenômeno. Combinar B-roll com gráficos e cenas 3D; não substituir toda a realidade por animação.
- Legendas sincronizadas em blocos curtos, com palavras-chave destacadas em verde-limão. Respeitar margens seguras e não cobrir informação importante.
- Cortes e transições acompanham a narração. Variar escala, composição e movimento; evitar animação repetitiva.

## Ritmo e narrativa
1. Abrir diretamente com a imagem mais forte e um gancho curto; sem vinheta ou saudação.
2. Apresentar uma ideia por vez, com mudança visual relevante quando a informação mudar.
3. Alternar cenas 3D, B-roll e gráficos conforme a necessidade factual.
4. Destacar números, locais, comparações e palavras essenciais sem poluir a tela.
5. Encerrar com conclusão ou payoff. CTA curto apenas quando couber naturalmente.

## Áudio
- Narração masculina em português brasileiro, voz Piper Cadu.
- Voz sempre clara e em primeiro plano. Música e efeitos discretos, sem competir com a fala.
- Legendas devem acompanhar a narração real; nunca usar áudio silencioso/falso como substituto.

## Qualidade e direitos
- Usar apenas mídia própria ou com licença compatível e registrar créditos exigidos.
- Não inventar imagens documentais, fatos, licenças ou créditos.
- Não inserir @, logotipos ou marcas d'água de terceiros.
- Verificar áudio, sincronização, legibilidade, duração, proporção, quadros pretos e integridade do MP4 antes de publicar.
- Não marcar como pronto se qualquer validação essencial falhar.

## Limite técnico
A especificação visual não significa que o workflow atual já renderize personagens ou ambientes 3D. Só declarar esse recurso implementado depois que o pipeline de renderização correspondente existir e passar por teste real.


---

## PARTE IV — GUIA TÉCNICO DE EDIÇÃO E NARRAÇÃO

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


---

## PARTE V — GERAÇÃO DE VOZ PIPER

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


---

## PARTE VI — PROCEDIMENTO DE MANUTENÇÃO DESTE ARQUIVO

- Toda mudança duradoura de identidade, agenda, ferramentas, integração, arquitetura, publicação, voz ou edição deve ser registrada aqui.
- Atualize a data da consolidação e o registro de alterações.
- Não deixe instruções divergentes em documentos paralelos. Se um documento antigo permanecer no repositório, trate-o apenas como arquivo histórico e não como instrução ativa.
- Ao terminar qualquer tarefa, informe: arquivos/código alterados, commit, testes executados, resultado comprovado e pendências.
- Não remova nem substitua este arquivo sem autorização expressa do usuário.

