# Bookmark Manager

**[Открыть демо на bookmarks.krealf.com](https://bookmarks.krealf.com/)**

Сервис для хранения закладок. Ищите ссылки по названию, описанию или URL, фильтруйте их по тегам, закрепляйте избранное и переносите прочитанное в архив.

[![TypeScript](https://img.shields.io/badge/TypeScript-6.x-blue?logo=typescript)](https://www.typescriptlang.org/)
[![React](https://img.shields.io/badge/React-19-blue?logo=react)](https://react.dev/)
[![Node.js](https://img.shields.io/badge/Node.js-22-green?logo=node.js)](https://nodejs.org/)
[![Express](https://img.shields.io/badge/Express-5.x-lightgrey?logo=express)](https://expressjs.com/)
[![MongoDB](https://img.shields.io/badge/MongoDB-8.0-green?logo=mongodb)](https://www.mongodb.com/)
[![Docker Compose](https://img.shields.io/badge/Docker_Compose-Supported-2496ED?logo=docker)](https://www.docker.com/)

---

## Архитектура проекта

Проект организован по мульти-репозиторной схеме с оркестрацией через Docker Compose и Git Submodules:

- **Frontend Client:** [bookmark-manager-fe](https://github.com/Krealf/bookmark-manager-fe) — React, TypeScript, Redux Toolkit, Vite, Nginx.
- **Backend API:** [bookmark-manager-be](https://github.com/Krealf/bookmark-manager-be) — Node.js, Express, TypeScript, Mongoose, JWT Auth.
- **Database:** MongoDB 8.0 с изолированным томом для персистентного хранения.

---

## Развёртывание в Coolify

1. Создайте ресурс типа **Public Repository**: `https://github.com/Krealf/bookmark-manager-infra`.
2. Ветка `main`, Build Pack **Docker Compose**, Base Directory `/`, Docker Compose Location `/docker-compose.yml`.
3. В Advanced включите загрузку Git Submodules (без неё каталоги frontend и backend будут пустыми).
4. В Environment Variables задайте значения из таблицы ниже. Сгенерируйте три независимых случайных значения, например командой `openssl rand -hex 32` (выполнить отдельно для каждого секрета).
5. Укажите домен `https://bookmarks.krealf.com` для сервиса `frontend` (внутренний порт 80) и настройте DNS для сервера Coolify. Не публикуйте порты MongoDB и backend: Nginx сам передаёт запросы `/api/` на `backend:5000`.
6. Нажмите Deploy. Проверьте здоровье трёх контейнеров, откройте домен и проверьте `/api/health`. Для cookie авторизации нужен HTTPS.

| Переменная | Значение |
|---|---|
| `MONGO_USER` | `master` по умолчанию |
| `MONGO_PASSWORD` | **Обязательная**, случайный длинный пароль; укажите исходное значение без URI-кодирования |
| `MONGO_DB_NAME` | `bookmark` по умолчанию |
| `JWT_ACCESS_SECRET` | **Обязательная**, отдельное случайное значение |
| `JWT_REFRESH_SECRET` | **Обязательная**, отдельное случайное значение |
| `CORS_ORIGIN` | `https://bookmarks.krealf.com` по умолчанию; замените при использовании другого домена |

Порты `MONGODB_PORT`, `BACKEND_PORT` и `FRONTEND_PORT` не используются основным compose-файлом. Исполняемый фронтенд использует относительный адрес `/api`, и переменная VITE_API_URL не нужна.

Backend получает исходные значения `MONGO_USER`, `MONGO_PASSWORD` и `MONGO_DB_NAME` отдельно и кодирует их для MongoDB URI самостоятельно. Не преобразовывайте пароль вручную (например, `@` в `%40`): это изменит пароль для базы.

**Существующая база:** том `mongodb_data` принадлежит ресурсу. При повторном развёртывании используйте прежние MongoDB имя пользователя, пароль и имя базы: параметры инициализации MongoDB не изменяют уже сохранённые учётные записи. Если создаёте новый ресурс и нужны прежние данные, предварительно сделайте резервную копию и восстановите её в новом томе. Не удаляйте старый ресурс или том до проверки данных на новом.

---

## Локальный запуск всего стека

Требования: Git, Docker Desktop (Docker Compose v2+).

```bash
git clone --recurse-submodules https://github.com/Krealf/bookmark-manager-infra.git
cd bookmark-manager-infra
cp .env.example .env
```

Заполните три обязательных секрета в `.env`; используйте разные значения. Для локального запуска оставьте `CORS_ORIGIN=http://localhost:3000`.

Затем запустите стек с локальным override-файлом:

```bash
docker compose -f docker-compose.yml -f docker-compose.local.yml config --quiet
docker compose -f docker-compose.yml -f docker-compose.local.yml up -d --build
docker compose -f docker-compose.yml -f docker-compose.local.yml ps
```

Веб-интерфейс доступен на http://localhost:3000, API — http://localhost:3000/api/ (проверка: http://localhost:3000/api/health). MongoDB и backend не публикуются наружу. Файл `docker-compose.local.yml` не используется Coolify.

---

## Управление контейнерами

- Логи: `docker compose -f docker-compose.yml -f docker-compose.local.yml logs -f`
- Остановить локальный стек без потери данных: `docker compose -f docker-compose.yml -f docker-compose.local.yml down`
- Обновить подмодули: `git submodule update --remote --merge`, затем повторить сборку.

Не используйте `down -v`, если нужно сохранить данные базы.
