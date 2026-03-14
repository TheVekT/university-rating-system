#!/bin/bash
set -e

REPO_URL="https://github.com/TheVekT/university-rating-system.git"
FOLDER_NAME="university-rating-system"

echo "🚀 Автоматичне розгортання 'University Rating'..."

if [ ! -d "$FOLDER_NAME" ]; then
    echo "📦 Клонуємо репозиторій з GitHub..."
    git clone $REPO_URL
else
    echo "📦 Репозиторій знайдено. Оновлюємо код..."
    cd $FOLDER_NAME
    git pull
    cd ..
fi

cd $FOLDER_NAME

echo "🐳 Запускаємо Docker (це може зайняти хвилину)..."
docker-compose down
docker-compose up --build -d

echo "✅ ГОТОВО! Система успішно розгорнута."
echo "🌐 Відкрийте у браузері посилання: http://localhost"