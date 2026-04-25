@echo off
:: Forzar que el script se ejecute en la carpeta donde esta guardado
cd /d "%~dp0"
echo INSTALANDO CURSOR JIGGLER...
:: 1. Crear entorno virtual si no existe
if not exist .venv (
    echo [1/4] Creando entorno virtual .venv...
    python -m venv .venv
) else (
    echo [1/4] El entorno virtual ya existe.
)
:: 2. Activar el entorno
echo [2/4] Activando entorno...
call .venv\Scripts\activate
:: 3. Actualizar pip e instalar dependencias
echo [3/4] Instalando librerias necesarias...
python -m pip install --upgrade pip
pip install pyinstaller
:: Instalar requisitos si existe el archivo
if exist requirements.txt (
    pip install -r requirements.txt
)
:: 4. Crear el ejecutable
echo [4/4] Generando archivo .exe...
pyinstaller --onefile --icon=cursor.ico Cursor-Jiggler.py
cd dist
explorer .
echo #===================================================
echo   PROCESO FINALIZADO
echo #===================================================
pause