# установка базового образа (host OS)
FROM python:3.11

# установка рабочей директории в контейнере
WORKDIR /app

# копирование содержимого локальной директории в рабочую директорию
COPY . /app

# установка зависимостей
RUN pip install --no-cache-dir --upgrade -r requirements.txt

