# Mundo do SE — módulo de animação 3D

Este módulo é separado do pipeline atual do Aleatory. Não altera filas, roteiros, workflows ou publicação existentes.

## Objetivo
Produzir uma série original em 3D com narrador, Theo, Maya, cenários recorrentes, diálogos, trilha e encerramento com três perguntas. Cada episódio final deverá ter no mínimo 20 minutos.

## Estrutura
- `episode01.json`: manifesto editável do episódio piloto.
- `blender/scene.py`: gerador procedural de cena 3D no Blender.
- `.github/workflows/mundo-do-se-3d-preview.yml`: renderização manual de uma prévia MP4 curta como teste visual.

## Estado real
Esta é a primeira fundação técnica, não um episódio de 20 minutos pronto. A prévia valida o render 3D e a exportação MP4. A etapa seguinte é integrar áudio de falas por personagem, sincronização labial, montagem de todas as cenas, validação de duração >= 1200 segundos e render final. Não publicar automaticamente.

## Como executar localmente
```bash
blender -b -P mundo-do-se/blender/scene.py -- --output /tmp/mundo-do-se-preview.mp4 --seconds 12
```

O script usa geometria procedural original, sem modelos ou personagens copiados. Os personagens são protótipos visuais iniciais; a identidade final deve ser aprovada antes da produção em escala.
