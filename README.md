# stake-token.com

Production-сайт Stake под приоритетные GEO США, Канада и Австралия.

## Статус

Завершён и опубликован 26 октября 2026 года.

- Production: https://stake-token.com/
- Vercel project: `stake-token-com`
- GitHub: `alyaboolata-byte/stake-token-com`
- Sitemap: 558 canonical URL
- Основные локали: 17 языков
- Приоритетные региональные хабы: `en-US`, `en-CA`, `en-AU`
- Microsoft Clarity: установлен
- Google и Яндекс verification-файлы: опубликованы
- Последний полный live-аудит: 558 из 558 URL отвечают 200, ошибок release gate нет

Корень домена служит только для определения языка, закрыт от индексации и переводит пользователя на подходящую локаль. Английская версия используется по умолчанию.

## Сборка

```sh
python3 build.py
python3 check.py
python3 audit_revision.py
```

Готовые страницы создаются в `dist/`. Исходники текстов находятся в `src/`, ассеты в `public/assets/`. Партнёрская ссылка этого домена задаётся в `build.py`.

## Инфраструктура

- Vercel project ID: `prj_GV2otaqRYKImD3WklPFKplPS1XhH`
- Vercel team ID: `team_r0IuCpQ56lXi60vMn9wDIEpR`
- `stake-token.com` подтверждён и обслуживается production-деплоем
- `www.stake-token.com` подтверждён и перенаправляется на основной домен кодом 308
