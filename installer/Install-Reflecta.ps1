$ErrorActionPreference = 'Stop'
$root = $PSScriptRoot
$appSource = Join-Path $root 'Payload\app'
$modelSource = Join-Path $root 'Payload\model'
$modelManifests = @(
    [pscustomobject]@{ Name='Qwen3 8B'; Relative='qwen3\8b' },
    [pscustomobject]@{ Name='Qwen2.5 7B'; Relative='qwen2.5\7b' }
)
$logPath = Join-Path $env:TEMP ('Reflecta-Install-' + [guid]::NewGuid().ToString('N') + '.log')

function Read-InstallPath {
    $defaultPath = Join-Path $env:LOCALAPPDATA 'Programs\Reflecta'
    Write-Host ''
    Write-Host 'Choose where Reflecta will be installed.' -ForegroundColor Cyan
    Write-Host "Press Enter for the default: $defaultPath"
    $answer = Read-Host 'Install folder'
    if ([string]::IsNullOrWhiteSpace($answer)) { return $defaultPath }
    return [IO.Path]::GetFullPath($answer.Trim().Trim('"'))
}

try {
    Clear-Host
    Write-Host 'REFLECTA SETUP' -ForegroundColor Cyan
    Write-Host 'Qwen3 8B and Qwen2.5 7B are included (about 9.9 GB total) and will be placed in Ollama shared storage.'
    Write-Host 'First extract the complete ZIP package before running this installer.'
    if (-not (Test-Path -LiteralPath $appSource)) {
        throw 'Setup files are incomplete. Extract all files from the ZIP, then run Install-Reflecta.cmd again.'
    }
    foreach ($model in $modelManifests) {
        $manifestPath = Join-Path $modelSource ('manifests\registry.ollama.ai\library\' + $model.Relative)
        if (-not (Test-Path -LiteralPath $manifestPath)) { throw ('Bundled model files are incomplete: ' + $model.Name) }
    }

    $installPath = Read-InstallPath
    $shortcutAnswer = Read-Host 'Create a desktop shortcut? [Y/n]'
    $createShortcut = $shortcutAnswer -notmatch '^(n|no)$'

    $modelRoot = Join-Path $env:USERPROFILE '.ollama\models'
    $blobsRoot = Join-Path $modelRoot 'blobs'
    New-Item -ItemType Directory -Path $blobsRoot -Force | Out-Null
    $requiredBlobNames = New-Object 'System.Collections.Generic.HashSet[string]' ([System.StringComparer]::OrdinalIgnoreCase)
    foreach ($model in $modelManifests) {
        $sourceManifest = Join-Path $modelSource ('manifests\registry.ollama.ai\library\' + $model.Relative)
        $manifestData = Get-Content -LiteralPath $sourceManifest -Raw | ConvertFrom-Json
        $digests = @($manifestData.config.digest) + @($manifestData.layers | ForEach-Object { $_.digest })
        foreach ($digest in $digests) {
            $blobName = $digest -replace '^sha256:', 'sha256-'
            if (-not (Test-Path -LiteralPath (Join-Path $modelSource ('blobs\' + $blobName)))) {
                throw ('A model data file is missing: ' + $blobName)
            }
            [void]$requiredBlobNames.Add($blobName)
        }
    }
    $blobFiles = @($requiredBlobNames | ForEach-Object { Get-Item -LiteralPath (Join-Path $modelSource ('blobs\' + $_)) })
    $totalBytes = ($blobFiles | Measure-Object -Property Length -Sum).Sum
    $completedBytes = 0L
    for ($i = 0; $i -lt $blobFiles.Count; $i++) {
        $source = $blobFiles[$i]
        $target = Join-Path $blobsRoot $source.Name
        if ((Test-Path -LiteralPath $target) -and (Get-Item -LiteralPath $target).Length -eq $source.Length) {
            $completedBytes += $source.Length
            Write-Progress -Activity 'Preparing Qwen3 8B and Qwen2.5 7B' -Status 'Model data already present' -PercentComplete (($completedBytes / $totalBytes) * 100)
            continue
        }
        $input = [IO.File]::OpenRead($source.FullName)
        $output = [IO.File]::Open($target,[IO.FileMode]::Create,[IO.FileAccess]::Write,[IO.FileShare]::None)
        try {
            $buffer = New-Object byte[] (8MB)
            $copied = 0L
            while (($read = $input.Read($buffer,0,$buffer.Length)) -gt 0) {
                $output.Write($buffer,0,$read)
                $copied += $read
                if (($copied % 67108864) -lt $buffer.Length -or $copied -eq $source.Length) {
                    $percent = (($completedBytes + $copied) / $totalBytes) * 100
                    Write-Progress -Activity 'Preparing Qwen3 8B and Qwen2.5 7B' -Status ("Copying model data: {0:N0} of {1:N0} MB" -f (($completedBytes + $copied) / 1MB),($totalBytes / 1MB)) -PercentComplete $percent
                }
            }
        } finally { $output.Dispose(); $input.Dispose() }
        $completedBytes += $source.Length
    }
    Write-Progress -Activity 'Preparing Qwen3 8B and Qwen2.5 7B' -Completed
    foreach ($model in $modelManifests) {
        $manifestSource = Join-Path $modelSource ('manifests\registry.ollama.ai\library\' + $model.Relative)
        $manifestTarget = Join-Path $modelRoot ('manifests\registry.ollama.ai\library\' + $model.Relative)
        New-Item -ItemType Directory -Path (Split-Path -Parent $manifestTarget) -Force | Out-Null
        Copy-Item -LiteralPath $manifestSource -Destination $manifestTarget -Force
    }
    Write-Host 'Qwen3 8B and Qwen2.5 7B are ready in the shared Ollama store.' -ForegroundColor Green

    Write-Host ''
    Write-Host ''
    Write-Host 'LIVE INSTALL PROGRESS' -ForegroundColor Cyan
    Write-Host 'Steps and package activity will appear below as they happen.' -ForegroundColor DarkGray
    Write-Host ''
    $core = Join-Path $appSource 'Install-Reflecta.Core.ps1'
    $powershell = Join-Path $PSHOME 'powershell.exe'
    $arguments = @('-NoProfile','-ExecutionPolicy','Bypass','-File',('"' + $core + '"'),'-InstallDirectory',('"' + $installPath + '"'),'-LogPath',('"' + $logPath + '"'))
    if ($createShortcut) { $arguments += '-CreateDesktopShortcut' }
    $process = Start-Process -FilePath $powershell -ArgumentList $arguments -PassThru -NoNewWindow
    $seenLines = 0
    while (-not $process.HasExited) {
        if (Test-Path -LiteralPath $logPath) {
            $logLines = @(Get-Content -LiteralPath $logPath -ErrorAction SilentlyContinue)
            while ($seenLines -lt $logLines.Count) {
                $line = [string]$logLines[$seenLines]
                if ($line -match '^STEP:') {
                    Write-Host ("`n>> " + $line.Substring(5).Trim()) -ForegroundColor Cyan
                } elseif ($line -match '^(Collecting|Downloading|Processing|Looking in links|Installing collected packages|Requirement already satisfied|Successfully installed|Successfully uninstalled|WARNING:|ERROR:|Retrying \()') {
                    Write-Host $line -ForegroundColor $(if ($line.StartsWith('ERROR:')) { 'Red' } elseif ($line.StartsWith('WARNING:') -or $line.StartsWith('Retrying')) { 'Yellow' } else { 'Gray' })
                }
                $seenLines++
            }
        }
        Start-Sleep -Seconds 1
        $process.Refresh()
    }
    if (Test-Path -LiteralPath $logPath) {
        $logLines = @(Get-Content -LiteralPath $logPath -ErrorAction SilentlyContinue)
        while ($seenLines -lt $logLines.Count) {
            $line = [string]$logLines[$seenLines]
            if ($line -match '^STEP:') { Write-Host ("`n>> " + $line.Substring(5).Trim()) -ForegroundColor Cyan }
            elseif ($line -match '^(Collecting|Downloading|Processing|Looking in links|Installing collected packages|Requirement already satisfied|Successfully installed|Successfully uninstalled|WARNING:|ERROR:|Retrying \()') { Write-Host $line -ForegroundColor Gray }
            $seenLines++
        }
    }
    if ($process.ExitCode -ne 0) {
        if (Test-Path $logPath) { Get-Content -LiteralPath $logPath -Tail 16 | ForEach-Object { Write-Host $_ -ForegroundColor Red } }
        throw "Reflecta setup stopped with error code $($process.ExitCode). Details: $logPath"
    }

    Write-Host ''
    Write-Host "Reflecta installed at: $installPath" -ForegroundColor Green
    if ($createShortcut) { Write-Host 'A desktop shortcut was created.' }
    $launchAnswer = Read-Host 'Launch Reflecta now? [y/N]'
    if ($launchAnswer -match '^(y|yes)$') {
        Start-Process -FilePath (Join-Path $installPath 'Start-Reflecta.cmd') -WorkingDirectory $installPath
    }
    Write-Host 'Setup completed successfully.' -ForegroundColor Green
} catch {
    Write-Host ''
    Write-Host ('SETUP FAILED: ' + $_.Exception.Message) -ForegroundColor Red
    if (Test-Path $logPath) { Write-Host "Setup log: $logPath" -ForegroundColor Yellow }
} finally {
    Write-Host ''
    [void](Read-Host 'Press Enter to close this window')
}
