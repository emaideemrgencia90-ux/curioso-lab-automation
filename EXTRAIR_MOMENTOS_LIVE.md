# Extrair melhores momentos de lives

Workflow: **Actions → Extrair melhores momentos de live (Shorts editados) → Run workflow**.

1. Cole a URL de um VOD/replay público do YouTube ou Twitch.
2. Marque a confirmação de que o conteúdo é seu ou você tem autorização.
3. Escolha de 1 a 5 Shorts e a duração.
4. Execute o workflow.
5. Quando terminar, baixe o artefato **shorts-editados-da-live** na execução.

O pacote contém vídeos MP4 verticais 9:16 já recortados, legendas queimadas na imagem, áudio normalizado, transcrição e relatório dos trechos escolhidos. Revise cada vídeo antes de publicar.

**Limitações importantes**
- Primeira versão processa VOD/replay encerrado; não captura transmissões ao vivo em tempo real.
- O acesso depende do que yt-dlp/plataforma permite. Não usa cookies nem contorna login, DRM, paywall ou restrições.
- Só use conteúdo próprio ou autorizado. A confirmação no formulário não concede direitos sobre conteúdo de terceiros.
- A seleção é heurística baseada na transcrição; não entende perfeitamente piadas, contexto visual ou momentos importantes sem fala. Verifique cortes e legendas.
- Não publica automaticamente e não altera os workflows/agendamentos atuais do canal.
- Pode falhar em VODs indisponíveis, muito longos ou com restrições da plataforma.
