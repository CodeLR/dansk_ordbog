# 🇩🇰 Dansk Ordbog — Danish–Russian Dictionary

[![Python](https://img.shields.io/badge/Python-3.10%2B-blue?logo=python)](https://www.python.org/)
[![FastAPI](https://img.shields.io/badge/FastAPI-Backend-009688?logo=fastapi)](https://fastapi.tiangolo.com/)
[![PostgreSQL](https://img.shields.io/badge/Database-PostgreSQL-4169E1?logo=postgresql)](https://www.postgresql.org/)
[![License](https://img.shields.io/badge/License-MIT-green.svg)](LICENSE)

**A Danish–Russian dictionary designed to make learning Danish easier.**

🌐 **Live application:** [danskordbog-frontend.vercel.app](https://danskordbog-frontend.vercel.app/)

---

## 🇬🇧 English

### About the Project

**Dansk Ordbog** is a Danish–Russian dictionary application created to help Russian-speaking users learn Danish and improve their vocabulary.

The project combines dictionary functionality with translation and speech-related services to make learning new Danish words more convenient.

The application consists of a frontend and a Python-based backend connected to a database and external services.

### Features

- 🇩🇰 Danish–Russian dictionary.
- 🔤 Word translation from Danish into Russian using DeepL API.
- 📚 Danish word gender detection (`en` / `et`) using Den Danske Ordbog (ordnet.dk).
- 🔊 Text-to-speech functionality through ElevenLabs integration.
- 🗄️ Database integration for storing and managing dictionary entries.
- ⚡ REST API powered by FastAPI.
- 🌐 Web-based frontend.

### Tech Stack

| Technology | Purpose |
|---|---|
| Python | Backend development |
| FastAPI | REST API |
| SQLAlchemy | Database ORM |
| PostgreSQL | Database |
| DeepL API | Danish–Russian translation |
| ElevenLabs | Text-to-speech integration |
| HTTPX | Asynchronous HTTP requests |
| Pydantic | Data validation |
| JavaScript / Frontend | User interface |

### Project Structure

```text
dansk_ordbog/
│
├── frontend/          # Frontend application
├── routers/           # API routes
├── image/             # Project images and assets
│
├── main.py            # FastAPI application entry point
├── database.py        # Database connection and configuration
├── model.py           # Database models
├── schemes.py         # Data schemas
├── crud.py             # Database operations
├── dependencies.py    # Application dependencies
├── translator.py      # Translation and word processing
├── check_db.py        # Database utilities
│
├── requirements.txt   # Python dependencies
└── README.md
```

### Getting Started

#### 1. Clone the repository

```bash
git clone https://github.com/CodeLR/dansk_ordbog.git
cd dansk_ordbog
```

#### 2. Create a virtual environment

```bash
python -m venv venv
```

Activate it:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

#### 3. Install dependencies

```bash
pip install -r requirements.txt
```

#### 4. Configure environment variables

Create a `.env` file in the project root:

```env
DATABASE_URL=your_database_connection_string
DEEPL_AUTH_KEY=your_deepl_api_key
```

Make sure your database is configured and accessible.

The application also uses ElevenLabs for speech-related functionality. Configure the corresponding API credentials according to the implementation in the TTS router.

#### 5. Run the backend

```bash
uvicorn main:app --reload
```

The API will be available at:

```text
http://127.0.0.1:8000
```

FastAPI interactive documentation:

```text
http://127.0.0.1:8000/docs
```

### External Services

- [DeepL API](https://www.deepl.com/pro-api) — translation services.
- [Den Danske Ordbog](https://ordnet.dk/ddo) — Danish word information and grammatical gender.
- [ElevenLabs](https://elevenlabs.io/) — text-to-speech services.

### Contributing

Contributions are welcome!

If you have ideas for improvements, new features, or bug fixes:

1. Fork the repository.
2. Create a new branch.
3. Make your changes.
4. Submit a Pull Request.

### Author

**CodeLR**

GitHub: [@CodeLR](https://github.com/CodeLR)

---

## 🇷🇺 Русский

### О проекте

**Dansk Ordbog** — это датско-русский словарь, созданный для русскоговорящих пользователей, которые изучают датский язык и хотят расширять свой словарный запас.

Проект объединяет функциональность словаря, автоматический перевод и инструменты для работы с произношением, делая изучение новых датских слов более удобным.

Приложение состоит из frontend и backend, написанного на Python, с подключением базы данных и внешних сервисов.

### Возможности

- 🇩🇰 Датско-русский словарь.
- 🔤 Перевод слов с датского на русский с помощью DeepL API.
- 📚 Определение грамматического рода датских существительных (`en` / `et`) с использованием Den Danske Ordbog (ordnet.dk).
- 🔊 Функциональность преобразования текста в речь через ElevenLabs.
- 🗄️ Подключение базы данных для хранения и управления словарными записями.
- ⚡ REST API на базе FastAPI.
- 🌐 Веб-интерфейс приложения.

### Используемые технологии

| Технология | Назначение |
|---|---|
| Python | Backend-разработка |
| FastAPI | REST API |
| SQLAlchemy | Работа с базой данных |
| PostgreSQL | База данных |
| DeepL API | Перевод с датского на русский |
| ElevenLabs | Преобразование текста в речь |
| HTTPX | Асинхронные HTTP-запросы |
| Pydantic | Валидация данных |
| JavaScript / Frontend | Пользовательский интерфейс |

### Структура проекта

```text
dansk_ordbog/
│
├── frontend/          # Frontend приложения
├── routers/           # API-маршруты
├── image/             # Изображения и ресурсы
│
├── main.py            # Точка входа FastAPI
├── database.py        # Подключение и настройка БД
├── model.py           # Модели базы данных
├── schemes.py         # Схемы данных
├── crud.py             # Операции с базой данных
├── dependencies.py    # Зависимости приложения
├── translator.py      # Перевод и обработка слов
├── check_db.py        # Инструменты проверки БД
│
├── requirements.txt   # Python-зависимости
└── README.md
```

### Установка и запуск

#### 1. Клонирование репозитория

```bash
git clone https://github.com/CodeLR/dansk_ordbog.git
cd dansk_ordbog
```

#### 2. Создание виртуального окружения

```bash
python -m venv venv
```

Активация:

**Windows:**
```bash
venv\Scripts\activate
```

**Linux / macOS:**
```bash
source venv/bin/activate
```

#### 3. Установка зависимостей

```bash
pip install -r requirements.txt
```

#### 4. Настройка переменных окружения

Создайте файл `.env` в корневой директории проекта:

```env
DATABASE_URL=your_database_connection_string
DEEPL_AUTH_KEY=your_deepl_api_key
```

Убедитесь, что база данных настроена и доступна.

Для работы функций озвучивания также необходимо настроить API-учётные данные ElevenLabs в соответствии с реализацией TTS-модуля.

#### 5. Запуск backend

```bash
uvicorn main:app --reload
```

После запуска API будет доступен по адресу:

```text
http://127.0.0.1:8000
```

Документация API:

```text
http://127.0.0.1:8000/docs
```

### Внешние сервисы

- [DeepL API](https://www.deepl.com/pro-api) — сервис перевода.
- [Den Danske Ordbog](https://ordnet.dk/ddo) — датский словарь для получения информации о словах и их грамматическом роде.
- [ElevenLabs](https://elevenlabs.io/) — сервис синтеза речи.

### Участие в разработке

Будем рады предложениям по улучшению проекта!

Если вы хотите предложить новую функциональность, исправить ошибку или улучшить существующий код:

1. Создайте Fork репозитория.
2. Создайте новую ветку.
3. Внесите необходимые изменения.
4. Отправьте Pull Request.

### Автор

**CodeLR**

GitHub: [@CodeLR](https://github.com/CodeLR)

---

⭐ Если проект оказался полезным, поставьте звезду репозиторию!

