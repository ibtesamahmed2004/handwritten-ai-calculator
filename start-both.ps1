# PowerShell script to start both frontend and backend
Write-Host "Starting Calculator Application..." -ForegroundColor Green

# Start Backend in a new terminal
Write-Host "Starting Backend..." -ForegroundColor Yellow
Start-Process pwsh -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\backend'; .\venv\Scripts\Activate.ps1; python main.py"

# Wait a moment for backend to start
Start-Sleep -Seconds 3

# Start Frontend in a new terminal
Write-Host "Starting Frontend..." -ForegroundColor Yellow
Start-Process pwsh -ArgumentList "-NoExit", "-Command", "cd '$PSScriptRoot\frontend'; npm run dev"

Write-Host "Both applications should be starting..." -ForegroundColor Green
Write-Host "Backend: http://localhost:8900" -ForegroundColor Cyan
Write-Host "Frontend: http://localhost:5173" -ForegroundColor Cyan
