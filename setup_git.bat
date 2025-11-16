@echo off
cd /d "C:\Users\nmemi\OneDrive\Escritorio\Julien\Convertirdor"

echo ========================================
echo Configurando Git para sudo-julien
echo ========================================
git config user.name "sudo-julien"
git config user.email "business@socialmask.org"

echo.
echo ========================================
echo Inicializando repositorio
echo ========================================
git init

echo.
echo ========================================
echo Agregando archivos
echo ========================================
git add .

echo.
echo ========================================
echo Haciendo commit
echo ========================================
git commit -m "Initial commit: Convertidor MP3"

echo.
echo ========================================
echo Configurando rama principal
echo ========================================
git branch -M main

echo.
echo ========================================
echo Conectando con GitHub
echo ========================================
git remote add origin https://github.com/sudo-julien/convert-mp3.git

echo.
echo ========================================
echo Subiendo a GitHub
echo ========================================
echo NOTA: Se abrira una ventana para autenticarte con GitHub
echo Usa las credenciales de la cuenta sudo-julien
echo.
git push -u origin main

echo.
echo ========================================
echo Proceso completado!
echo ========================================
pause
