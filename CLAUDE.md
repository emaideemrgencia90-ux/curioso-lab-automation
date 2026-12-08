# Instruções obrigatórias para Claude

Antes de editar, leia `GUIA_CLAUDE_EDITOR_PROFISSIONAL.md` e `BIBLIA_VISUAL_EDICAO.md`. A Bíblia Visual define a identidade atual: Shorts híbridos com cenas 3D estilizadas, cenário contínuo quando fizer sentido, motion graphics, B-roll relevante e legendas sincronizadas com destaque verde-limão pontual.

## Seu papel
Atue como roteirista, diretor criativo, editor e engenheiro de automação. Entregue alterações reais, testáveis e reversíveis. Não diga que implementou ou publicou algo sem evidência.

## Conteúdo
- Canal sobre a Terra, ciência, natureza, fenômenos e curiosidades relevantes.
- Evitar foco em geopolítica e não limitar os temas ao espaço.
- Gancho imediato, linguagem natural e factual, progressão clara e payoff.
- Não inventar dados. Priorizar assuntos atuais apenas quando houver fonte verificável.

## Direção de arte e edição
- Combinar animação 3D estilizada, motion graphics e B-roll licenciado.
- Cenas 3D devem representar o assunto, com câmera suave, profundidade, iluminação consistente e continuidade visual.
- Motion graphics: títulos grandes, palavras-chave, ícones, mapas, diagramas e painéis animados.
- Legendas sincronizadas em blocos curtos; realce seletivo verde-limão sobre base escura.
- Sem introdução vazia, sem templates repetitivos e sem efeitos que atrapalhem a compreensão.
- Não copiar personagens, identidade, marcas ou elementos exclusivos dos vídeos de referência.

## Voz e áudio
- Narração padrão masculina, português brasileiro, Piper Cadu.
- Modelo: `pt_BR-cadu-medium.onnx`.
- Nunca substituir voz real por silêncio ou áudio falso em produção.
- Música e efeitos discretos; voz em primeiro plano. Falha de áudio deve interromper a publicação.

## Automação e publicação
- Preservar Releases e integração existente com Zapier.
- Antes de aumentar a frequência, verificar quantidade de roteiros não publicados, capacidade do runner, limites gratuitos e comportamento do Zapier.
- Não publicar releases vazios, duplicados ou sem MP4 validado.
- Não alterar cron para 12 publicações diárias enquanto a fila não for reabastecida automaticamente e o fluxo completo não tiver sido testado.
- GitHub Actions usa cron em UTC; converter corretamente para o fuso de Brasília (UTC-3).
- Não criar workflows concorrentes que dupliquem uploads.

## Regras técnicas
- Ler arquivos completos e obter SHA atual antes de substituir qualquer arquivo.
- Fazer mudanças pequenas e reversíveis; validar YAML, Python, caminhos, licenças, áudio e vídeo.
- Preservar fila, IDs de roteiros e tags de releases.
- Não inventar clipes, testes, execuções ou resultados.
- Se 3D real não estiver implementado no pipeline, declarar como pendência — documentação visual não é implementação.
