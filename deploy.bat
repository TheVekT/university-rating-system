@echo off
chcp 65001 >nul
color 0A

set REPO_URL=https://github.com/TheVekT/university-rating-system.git
set FOLDER_NAME=university-rating-system

echo ===================================================
echo 🚀 Автоматичне розгортання "University Rating"
echo ===================================================

IF NOT EXIST "%FOLDER_NAME%" (
    echo 📦 Клонуємо репозиторій з GitHub...
    git clone %REPO_URL%
) ELSE (
    echo 📦 Репозиторій знайдено. Оновлюємо код...
    cd %FOLDER_NAME%
    git pull
    cd ..
)

cd %FOLDER_NAME%

echo.
echo 🐳 Запускаємо Docker (це може зайняти хвилину)...
docker-compose down
docker-compose up --build -d

echo.
echo ===================================================
echo ✅ ГОТОВО! Система успішно розгорнута.
echo 🌐 Відкрийте у браузері посилання: http://localhost
echo ===================================================
pause