# Vídeo "case de resultados" da Veloce (Remotion)

- `veloce.mp4`: feed 1:1 (1080x1080). `veloce-stories.mp4`: Stories 9:16 (1080x1920). Duração 1min47s.
- `remotion-src/Video.tsx`: as cenas já adaptadas. Para regerar, substitua o `src/Video.tsx` do template case-remotion-template.
- `remotion-src/b1..b9.mp3`: narração (ElevenLabs, voz Rafael Valente, eleven_v4). Copiar para `public/` junto com `veloce.png`, o logo do site.
- Renderizar com `--concurrency=1 --gl=swangle`. Com concorrência 2, alguns quadros saíam incompletos e o vídeo piscava.
- Dados reais tirados do Search Console e do GA4 em 22/12/2026:
  - semanas de 19/10 a 14/12;
  - posições: 19/10–15/11 vs 24/11–21/12;
  - funil: 18/10–21/12, com 66 pessoas que clicaram no WhatsApp (contact_link_click, todos os canais).
