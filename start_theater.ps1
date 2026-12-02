$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
if (Test-Path -LiteralPath '.\venv\Scripts\python.exe') { $theaterPython = '.\venv\Scripts\python.exe' }
elseif (Test-Path -LiteralPath '..\venv\Scripts\python.exe') { $theaterPython = '..\venv\Scripts\python.exe' }
else { throw 'Создайте venv и установите requirements.txt по инструкции README.md' }
& $theaterPython manage.py migrate
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $theaterPython manage.py load_theater_data
if ($LASTEXITCODE -ne 0) { exit $LASTEXITCODE }
& $theaterPython manage.py runserver 127.0.0.1:8001
