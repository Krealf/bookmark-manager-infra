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

## Быстрый запуск всего стека

### Требования
- [Git](https://git-scm.com/)
- [Docker Desktop](https://www.docker.com/products/docker-desktop/) (Docker Compose v2+)

### Шаги установки:

1. Склонируйте репозиторий вместе со всеми подмодулями:
```bash
git clone --recurse-submodules https://github.com/krealf/bookmark-manager-infra.git
cd bookmark-manager-infra
```

2. Создайте файл переменных окружения:
```bash
cp .env.example .env
```

Пример конфигурации:
```env
# MongoDB
MONGO_USER=master
MONGO_PASSWORD=master123
MONGO_DB_NAME=bookmark
MONGODB_PORT=27017

# Backend
BACKEND_PORT=5000
# Для каждого токена сгенерируйте отдельный случайный ключ.
JWT_ACCESS_SECRET=replace_with_access_secret
JWT_REFRESH_SECRET=replace_with_refresh_secret
CORS_ORIGIN="http://localhost:3000"

# Frontend
FRONTEND_PORT=3000
```

3. Сборка и запуск контейнеров в фоновом режиме:
```bash
docker compose up -d --build
```

4. Проверьте статус работы сервисов:
```bash
docker compose ps
```

---

## Доступ к сервисам

- **Веб-интерфейс:** [http://localhost:3000](http://localhost:3000)
- **Backend API:** [http://localhost:5000](http://localhost:5000)
- **MongoDB порт:** `localhost:27017`

---

## Управление контейнерами

- **Просмотр логов в реальном времени:**
  ```bash
  docker compose logs -f
  ```
- **Просмотр логов конкретного сервиса:**
  ```bash
  docker compose logs -f backend
  ```
- **Остановка всех сервисов:**
  ```bash
  docker compose down
  ```
- **Остановка с удалением базы данных:**
  ```bash
  docker compose down -v
  ```

- **Обновление подмодулей до последних версий:**
  ```bash
  git submodule update --remote --merge
  docker compose up -d --build
  ```
