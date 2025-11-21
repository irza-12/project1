$ErrorActionPreference = "Continue"
cd "C:\Users\Hype AMD\Music\bytefest-sampedia"

Write-Host "Starting Next.js server..." -ForegroundColor Green
& npm start

Write-Host "Server exited. Restarting..." -ForegroundColor Yellow
Start-Sleep -Seconds 2
& npm start
