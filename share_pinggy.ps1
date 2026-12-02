param([int]$Port = 8011)
$ErrorActionPreference = 'Stop'
Set-Location -LiteralPath $PSScriptRoot
$connector = (Get-Command ssh.exe -ErrorAction Stop).Source
if (Test-Path -LiteralPath '.\venv\Scripts\python.exe') { $theaterPython = (Resolve-Path '.\venv\Scripts\python.exe').Path }
elseif (Test-Path -LiteralPath '..\venv\Scripts\python.exe') { $theaterPython = (Resolve-Path '..\venv\Scripts\python.exe').Path }
else { throw 'Python environment not found. Follow README.md first.' }
if (Get-NetTCPConnection -LocalPort $Port -State Listen -ErrorAction SilentlyContinue) { throw "Port $Port is busy. Stop the previous share or use another -Port value." }
$logDirectory = Join-Path $PSScriptRoot '.tunnel'
New-Item -ItemType Directory -Path $logDirectory -Force | Out-Null
$runId = [guid]::NewGuid().ToString('N')
$errorLog = Join-Path $logDirectory "$runId-error.log"
$outputLog = Join-Path $logDirectory "$runId-output.log"
$savedEnv = @{}
$keys = @('DJANGO_ALLOWED_HOSTS','DJANGO_CSRF_TRUSTED_ORIGINS','DJANGO_DEBUG','DJANGO_TUNNEL','DJANGO_SECRET_KEY')
foreach ($key in $keys) { $savedEnv[$key] = [Environment]::GetEnvironmentVariable($key, 'Process') }
$keyPath = Join-Path $logDirectory 'pinggy_session_key'
if (-not (Test-Path -LiteralPath $keyPath)) {
    & $theaterPython -c "import subprocess,sys; subprocess.run(['ssh-keygen.exe','-q','-t','ed25519','-f',sys.argv[1],'-N',''],check=True)" $keyPath
    if ($LASTEXITCODE -ne 0) { throw 'Could not create a separate demo SSH key.' }
}
$knownHosts = Join-Path $logDirectory 'known_hosts'
$tunnelProcess = $null
try {
    $tunnelProcess = Start-Process -FilePath $connector -ArgumentList @('-T','-p','443','-o','ConnectTimeout=15','-o','ServerAliveInterval=30','-o','StrictHostKeyChecking=accept-new','-o',"UserKnownHostsFile=$knownHosts",'-i',$keyPath,'-o','IdentitiesOnly=yes','-o','BatchMode=yes','-R',"0:127.0.0.1:$Port",'free.pinggy.io') -WindowStyle Hidden -PassThru -RedirectStandardError $errorLog -RedirectStandardOutput $outputLog
    $publicUrl = $null
    for ($attempt = 0; $attempt -lt 60; $attempt++) {
        Start-Sleep -Seconds 1
        $logs = ''
        if (Test-Path -LiteralPath $errorLog) { $logs += Get-Content -LiteralPath $errorLog -Raw }
        if (Test-Path -LiteralPath $outputLog) { $logs += Get-Content -LiteralPath $outputLog -Raw }
        if ($logs -match 'https://[a-z0-9-]+\.(?:run\.pinggy-free\.link|free\.pinggy\.net|a\.free\.pinggy\.link|a\.free\.pinggy\.online|a\.free\.pinggy\.io)') { $publicUrl = $Matches[0]; break }
        if ($tunnelProcess.HasExited) { throw "Tunnel stopped. Details: $logs" }
    }
    if (-not $publicUrl) { throw "No public URL received. Inspect $errorLog" }
    $env:DJANGO_ALLOWED_HOSTS = ([uri]$publicUrl).Host
    $env:DJANGO_CSRF_TRUSTED_ORIGINS = $publicUrl
    $env:DJANGO_DEBUG = '0'
    $env:DJANGO_TUNNEL = '1'
    $env:DJANGO_SECRET_KEY = (& $theaterPython -c 'import secrets; print(secrets.token_urlsafe(64))').Trim()
    Write-Host ''
    Write-Host "SHARE THIS LINK: $publicUrl" -ForegroundColor Green
    Write-Host 'Keep this terminal open. Press Ctrl+C to stop the server and tunnel.'
    Write-Host 'Free Pinggy links expire after 60 minutes. Restart this script to get a new link.'
    Write-Host "Local demo server: http://127.0.0.1:$Port"
    Set-Content -LiteralPath (Join-Path $logDirectory 'current-url.txt') -Value $publicUrl -Encoding UTF8
    # Serve bundled static assets while DEBUG stays off for the public demo.
    & $theaterPython manage.py runserver "127.0.0.1:$Port" --noreload --insecure
} finally {
    if ($tunnelProcess -and -not $tunnelProcess.HasExited) { Stop-Process -Id $tunnelProcess.Id -ErrorAction SilentlyContinue }
    foreach ($key in $keys) { [Environment]::SetEnvironmentVariable($key, $savedEnv[$key], 'Process') }
}
