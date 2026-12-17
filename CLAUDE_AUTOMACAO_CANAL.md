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
- Meta editorial atual: aproximadamente 15 minutos; o workflow aceita duração real entre 15 e 16 minutos.
- Estrutura sugerida: abertura forte → promessa do vídeo → blocos com progressão → exemplos/demonstrações → síntese/payoff → CTA breve.
- Cada bloco deve acrescentar informação; evitar repetir a mesma ideia para preencher duração.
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
| Short 1 | Diário | 09:00 | 12:00 |
| Short 2 | Diário | 12:00 | 15:00 |
| Short 3 | Diário | 15:00 | 18:00 |
| Short 4 | Diário | 18:00 | 21:00 |
| Short 5 | Diário | 21:00 | 00:00 |
| Vídeo longo | Diário | 03:00 | 06:00 |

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
- Gera o vídeo e os metadados; verifica MP4, tamanho, presença de vídeo e áudio, 1920x1080 e duração entre 8 e 12 minutos.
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


## Atualização de frequência — 17/12/2026
- Meta confirmada pelo usuário: 5 Shorts por dia e 1 vídeo longo diário de aproximadamente 15 minutos.
- Shorts agendados às 09:00, 12:00, 15:00, 18:00 e 21:00 (Brasília); crons UTC: 12:00, 15:00, 18:00, 21:00 e 00:00.
- Vídeo longo agendado diariamente às 03:00 (Brasília), cron UTC 06:00; validação de duração ajustada para 15–16 minutos.
- Concorrência dos workflows alterada para não cancelar execuções já iniciadas.
- Commits: `fbb6ecd` (Shorts) e `c3151b1` (vídeo longo). Agendamento salvo; execução diária e publicação ponta a ponta ainda não validadas.


- Em 17/12/2026, horário diário do vídeo longo ajustado de 03:00 para **19:30 (America/Sao_Paulo)**, cron UTC `30 22 * * *`, a pedido do usuário.
