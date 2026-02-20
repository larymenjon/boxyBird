@echo off
setlocal

REM Build do jogo para Windows (.exe + assets embutidos)
REM Requer: Python + pip + pyinstaller

python -m pip install --upgrade pip
python -m pip install -r requirements.txt
python -m pip install pyinstaller

pyinstaller --noconfirm --clean --onefile --windowed ^
  --name Sobrevivencia2D ^
  --add-data "jogo\assets;assets" ^
  jogo\main.py

echo.
echo Build concluido. Executavel em: dist\Sobrevivencia2D.exe
endlocal
