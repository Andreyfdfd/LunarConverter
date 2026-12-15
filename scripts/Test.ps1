$ErrorActionPreference = "Stop"
try {
    Push-Location (Join-Path $PSScriptRoot "..")
    try {
        Write-Progress -Activity "Lunar Converter" -Status "Checking Python" -PercentComplete 10
        $Python = Join-Path (Get-Location) ".venv/Scripts/python.exe"
        if (-not (Test-Path $Python)) {
            py -3.12 -m venv .venv
            if ($LASTEXITCODE -ne 0) { throw "Python 3.12 environment creation failed" }
        }
        Write-Progress -Activity "Lunar Converter" -Status "Installing test dependencies" -PercentComplete 35
        & $Python -m pip install -e ".[test]"
        if ($LASTEXITCODE -ne 0) { throw "Dependency installation failed" }
        Write-Progress -Activity "Lunar Converter" -Status "Running tests" -PercentComplete 70
        & $Python -m pytest -v
        if ($LASTEXITCODE -ne 0) { throw "Tests failed" }
        Write-Host "[OK] Tests passed" -ForegroundColor Green
    } finally { Pop-Location }
} finally { Write-Progress -Activity "Lunar Converter" -Completed }
