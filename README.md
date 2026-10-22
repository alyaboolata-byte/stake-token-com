# stake-token.com

Исходники сайта на 17 языках. Статический генератор без зависимостей Python.

## Сборка

```sh
python3 build.py
python3 check.py
```

Готовые страницы создаются в `dist/`. Исходники текстов находятся в `src/`; локальные официальные ассеты — в `public/assets/`. Партнёрская ссылка задана только для этого домена в `build.py`.

Для повторной отрисовки баннеров: `python3 build.py --banners`, затем `node render-banners.cjs` с установленным `sharp`. Экспортированные баннеры уже включены в исходники, поэтому обычная сборка не требует рендерера.

## Статус

Это рабочая сборка, не завершённый production-релиз. Открытые пункты указаны в `research/release-status.md` и `research/technical-audit.json`. Техническая успешная сборка не подтверждает индексацию, позиции или завершённую редакторскую приёмку.

## Инфраструктура

- GitHub: `alyaboolata-byte/stake-token-com`, закрытый репозиторий.
- Vercel: `stake-token-com`, `prj_GV2otaqRYKImD3WklPFKplPS1XhH`.
- Team: `team_r0IuCpQ56lXi60vMn9wDIEpR`.
- Домен `stake-token.com` добавлен и подтверждён в Vercel. Публичный production-деплой не выполнялся.

Секретов и ключей доступа в исходниках нет.
