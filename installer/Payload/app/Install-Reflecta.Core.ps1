param(
    [string]$InstallDirectory = (Join-Path $env:LOCALAPPDATA 'Programs\Reflecta'),
    [switch]$CreateDesktopShortcut,
    [string]$LogPath
)

$ErrorActionPreference = 'Stop'
if ($LogPath) { Set-Content -LiteralPath $LogPath -Value 'STEP: Preparing installation' -Encoding UTF8 }
trap {
    if ($LogPath) { Add-Content -LiteralPath $LogPath ("ERROR: " + $_.Exception.Message) -Encoding UTF8 }
    exit 1
}
$Ollama = Join-Path $env:LOCALAPPDATA 'Programs\Ollama\ollama.exe'

function Find-Ollama {
    $command = Get-Command ollama -ErrorAction SilentlyContinue
    if ($command) { return $command.Source }
    if (Test-Path $Ollama) { return $Ollama }
    $known = Join-Path $env:LOCALAPPDATA 'Programs\Ollama\ollama.exe'
    if (Test-Path $known) { return $known }
    return $null
}

function Find-Python {
    $candidates = New-Object System.Collections.Generic.List[string]
    $roots = @(
        (Join-Path $env:LOCALAPPDATA 'Programs\Python'),
        (Join-Path $env:ProgramFiles 'Python'),
        (Join-Path ${env:ProgramFiles(x86)} 'Python'),
        (Join-Path $env:USERPROFILE 'AppData\Local\Programs\Python')
    ) | Where-Object { $_ }
    foreach ($root in $roots) {
        if (Test-Path -LiteralPath $root) {
            Get-ChildItem -LiteralPath $root -Directory -ErrorAction SilentlyContinue | ForEach-Object {
                $candidate = Join-Path $_.FullName 'python.exe'
                if (Test-Path -LiteralPath $candidate) { $candidates.Add($candidate) }
            }
        }
    }

    foreach ($registryPath in @('HKCU:\Software\Python\PythonCore','HKLM:\Software\Python\PythonCore','HKLM:\Software\WOW6432Node\Python\PythonCore')) {
        if (Test-Path $registryPath) {
            foreach ($versionKey in (Get-ChildItem -LiteralPath $registryPath -ErrorAction SilentlyContinue)) {
                $installKey = Join-Path $versionKey.PSPath 'InstallPath'
                if (Test-Path $installKey) {
                    $key = Get-Item -LiteralPath $installKey -ErrorAction SilentlyContinue
                    $exe = $key.GetValue('ExecutablePath')
                    $installRoot = $key.GetValue('')
                    if (-not $exe -and $installRoot) { $exe = Join-Path $installRoot 'python.exe' }
                    if ($exe -and (Test-Path -LiteralPath $exe)) { $candidates.Add($exe) }
                }
            }
        }
    }

    foreach ($command in (Get-Command python -All -ErrorAction SilentlyContinue)) {
        if ($command.Source -and $command.Source -notlike '*WindowsApps*' -and (Test-Path -LiteralPath $command.Source)) { $candidates.Add($command.Source) }
    }

    $launcherCandidates = @((Join-Path $env:LOCALAPPDATA 'Programs\Python\Launcher\py.exe'))
    $pyCommand = Get-Command py -ErrorAction SilentlyContinue
    if ($pyCommand) { $launcherCandidates += $pyCommand.Source }
    foreach ($launcher in ($launcherCandidates | Select-Object -Unique)) {
        if (Test-Path -LiteralPath $launcher) {
            $launcherOutput = & $launcher -0p 2>$null
            foreach ($line in $launcherOutput) {
                if ($line -match '([A-Za-z]:\\.*?python(?:w)?\.exe)\s*$') { $candidates.Add($Matches[1].Trim()) }
            }
        }
    }

    foreach ($candidate in ($candidates | Select-Object -Unique)) {
        if (-not (Test-Path -LiteralPath $candidate)) { continue }
        & $candidate -c 'import sys; sys.exit(0 if (3,10) <= sys.version_info[:2] < (3,14) else 1)' *> $null
        if ($LASTEXITCODE -eq 0) { return $candidate }
    }
    return $null
}

if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Checking Python' -Encoding UTF8 } else { Write-Host 'Checking Python...' -ForegroundColor Cyan }
$python = Find-Python
if (-not $python) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        throw 'Python 3.12 and winget are required. Install Python 3.12, then run this installer again.'
    }
    if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Installing Python 3.12' -Encoding UTF8 }
    winget install --id Python.Python.3.12 --exact --source winget --scope user --silent --accept-package-agreements --accept-source-agreements *>> $LogPath
    $python = Find-Python
    if (-not $python) {
        if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Repairing existing Python installation' -Encoding UTF8 }
        winget install --id Python.Python.3.12 --exact --source winget --scope user --silent --force --accept-package-agreements --accept-source-agreements *>> $LogPath
        $python = Find-Python
    }
    if (-not $python) { throw 'A compatible Python installation could not be found after setup or repair.' }
}
if (-not $python) { throw 'No compatible Python 3.10–3.13 installation was found.' }

if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Checking Ollama' -Encoding UTF8 }
$ollamaPath = Find-Ollama
if (-not $ollamaPath) {
    if (-not (Get-Command winget -ErrorAction SilentlyContinue)) {
        throw 'Ollama is required. Install it from https://ollama.com/download/windows, then run this installer again.'
    }
    if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Installing Ollama' -Encoding UTF8 }
    winget install --id Ollama.Ollama --exact --source winget --scope user --silent --accept-package-agreements --accept-source-agreements *>> $LogPath
    if ($LASTEXITCODE -ne 0) { throw 'Ollama installation failed.' }
    $ollamaPath = Find-Ollama
}
if (-not $ollamaPath) { throw 'Ollama installation was not detected. Restart PowerShell and run setup again.' }

if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Copying Reflecta files' -Encoding UTF8 }
New-Item -ItemType Directory -Path $InstallDirectory -Force | Out-Null
$source = $PSScriptRoot
Get-ChildItem -LiteralPath $source -Force | Where-Object { $_.Name -notin @('.git', '.venv', '__pycache__', 'Install-Reflecta.ps1', 'Install-Reflecta.Core.ps1', 'Run-Setup.cmd') } | ForEach-Object {
    Copy-Item -LiteralPath $_.FullName -Destination $InstallDirectory -Recurse -Force
}

$pythonArgs = @('-m', 'venv', (Join-Path $InstallDirectory '.venv'))
if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Preparing the app environment' -Encoding UTF8 }
& $python @pythonArgs
if ($LASTEXITCODE -ne 0) { throw 'Could not create the Reflecta Python environment.' }
$venvPython = Join-Path $InstallDirectory '.venv\Scripts\python.exe'
if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Installing bundled application packages (offline)' -Encoding UTF8 }
$wheelhouse = Join-Path $InstallDirectory 'wheelhouse'
if (-not (Test-Path -LiteralPath $wheelhouse)) { throw 'Bundled Python packages are missing from the installer.' }
& $venvPython -m pip install --disable-pip-version-check --no-index --find-links $wheelhouse -r (Join-Path $InstallDirectory 'requirements.txt') *>> $LogPath
if ($LASTEXITCODE -ne 0) { throw 'Reflecta dependencies could not be installed.' }

$launcher = Join-Path $InstallDirectory 'Start-Reflecta.cmd'
$ensureService = Join-Path $InstallDirectory 'Ensure-Ollama.ps1'
@'
param([string]$OllamaExecutable)
$ErrorActionPreference = 'Stop'
try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 2 | Out-Null; exit 0 } catch { }
Start-Process -FilePath $OllamaExecutable -ArgumentList 'serve' -WindowStyle Hidden
for ($i = 0; $i -lt 30; $i++) {
    try { Invoke-RestMethod 'http://127.0.0.1:11434/api/tags' -TimeoutSec 2 | Out-Null; exit 0 } catch { Start-Sleep -Seconds 2 }
}
Write-Error 'Ollama did not start. Open the Ollama app and try again.'
exit 1
'@ | Set-Content -LiteralPath $ensureService -Encoding UTF8
@"
@echo off
cd /d "%~dp0"
set OLLAMA_HOST=http://127.0.0.1:11434
set MINDMIRROR_MODEL=qwen3:8b
powershell.exe -NoProfile -ExecutionPolicy Bypass -File "%~dp0Ensure-Ollama.ps1" -OllamaExecutable "$ollamaPath"
if errorlevel 1 (
    pause
    exit /b 1
)
"%~dp0.venv\Scripts\python.exe" -m streamlit run app.py --server.address 127.0.0.1 --browser.gatherUsageStats false
"@ | Set-Content -LiteralPath $launcher -Encoding ASCII

if ($CreateDesktopShortcut) {
    if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Creating desktop shortcut' -Encoding UTF8 }
    $shortcutPath = Join-Path ([Environment]::GetFolderPath('Desktop')) 'Reflecta.lnk'
    $shell = New-Object -ComObject WScript.Shell
    $shortcut = $shell.CreateShortcut($shortcutPath)
    $shortcut.TargetPath = $launcher
    $shortcut.WorkingDirectory = $InstallDirectory
    $shortcut.Description = 'Launch private, local Reflecta'
    $appIcon = Join-Path $InstallDirectory 'assets\reflecta.ico'
    if (Test-Path -LiteralPath $appIcon) { $shortcut.IconLocation = $appIcon + ',0' }
    $shortcut.Save()
}
if ($LogPath) { Add-Content -LiteralPath $LogPath 'STEP: Installation complete' -Encoding UTF8 }
Write-Host "Reflecta is ready in $InstallDirectory" -ForegroundColor Green
