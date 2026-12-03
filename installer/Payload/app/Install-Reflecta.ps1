param(
    [string]$InstallDirectory = (Join-Path $env:LOCALAPPDATA 'Programs\Reflecta')
)

$ErrorActionPreference = 'Stop'
Add-Type -AssemblyName System.Windows.Forms
Add-Type -AssemblyName System.Drawing
[System.Windows.Forms.Application]::EnableVisualStyles()
$corePath = Join-Path $PSScriptRoot 'Install-Reflecta.Core.ps1'
if (-not (Test-Path -LiteralPath $corePath)) {
    [System.Windows.Forms.MessageBox]::Show('The installer files are incomplete. Please extract the full setup package and try again.', 'Reflecta Setup', 'OK', 'Error') | Out-Null
    exit 1
}

$navy = [System.Drawing.Color]::FromArgb(12, 20, 36)
$panelColor = [System.Drawing.Color]::FromArgb(18, 29, 48)
$cyan = [System.Drawing.Color]::FromArgb(56, 189, 248)
$ink = [System.Drawing.Color]::FromArgb(238, 244, 252)
$muted = [System.Drawing.Color]::FromArgb(164, 180, 200)
$state = @{ Process = $null; LogPath = $null; InstallPath = $InstallDirectory; LaunchAfter = $false; Success = $false }

$form = New-Object System.Windows.Forms.Form
$form.Text = 'Reflecta Setup'
$form.StartPosition = 'CenterScreen'
$form.Size = New-Object System.Drawing.Size(760, 590)
$form.MinimumSize = New-Object System.Drawing.Size(760, 590)
$form.MaximumSize = New-Object System.Drawing.Size(760, 590)
$form.BackColor = $navy
$form.ForeColor = $ink
$form.Font = New-Object System.Drawing.Font('Segoe UI', 10)
$form.FormBorderStyle = 'FixedDialog'
$form.MaximizeBox = $false
$form.MinimizeBox = $false

$header = New-Object System.Windows.Forms.Panel
$header.Dock = 'Top'
$header.Height = 126
$header.BackColor = [System.Drawing.Color]::FromArgb(15, 30, 53)
$form.Controls.Add($header)

$brand = New-Object System.Windows.Forms.Label
$brand.Text = 'SAHAR NAYERI  /  REFLECTA'
$brand.Location = New-Object System.Drawing.Point(36, 24)
$brand.Size = New-Object System.Drawing.Size(630, 22)
$brand.ForeColor = $cyan
$brand.Font = New-Object System.Drawing.Font('Segoe UI Semibold', 9)
$header.Controls.Add($brand)

$heading = New-Object System.Windows.Forms.Label
$heading.Text = 'A clearer space to think.'
$heading.Location = New-Object System.Drawing.Point(34, 51)
$heading.Size = New-Object System.Drawing.Size(680, 42)
$heading.ForeColor = $ink
$heading.Font = New-Object System.Drawing.Font('Segoe UI Semibold', 23)
$header.Controls.Add($heading)

$stepLabel = New-Object System.Windows.Forms.Label
$stepLabel.Text = 'WELCOME'
$stepLabel.Location = New-Object System.Drawing.Point(38, 101)
$stepLabel.Size = New-Object System.Drawing.Size(650, 18)
$stepLabel.ForeColor = $muted
$stepLabel.Font = New-Object System.Drawing.Font('Segoe UI', 8)
$header.Controls.Add($stepLabel)

$content = New-Object System.Windows.Forms.Panel
$content.Location = New-Object System.Drawing.Point(36, 145)
$content.Size = New-Object System.Drawing.Size(680, 320)
$content.BackColor = $navy
$form.Controls.Add($content)

function New-PagePanel {
    $page = New-Object System.Windows.Forms.Panel
    $page.Location = New-Object System.Drawing.Point(0, 0)
    $page.Size = New-Object System.Drawing.Size(680, 320)
    $page.BackColor = $navy
    $content.Controls.Add($page)
    return $page
}

function New-PageLabel($page, [string]$text, [int]$x, [int]$y, [int]$w, [int]$h, [int]$size = 11, [bool]$bold = $false, [System.Drawing.Color]$color = $ink) {
    $label = New-Object System.Windows.Forms.Label
    $label.Text = $text
    $label.Location = New-Object System.Drawing.Point($x, $y)
    $label.Size = New-Object System.Drawing.Size($w, $h)
    $label.ForeColor = $color
    $style = if ($bold) { [System.Drawing.FontStyle]::Bold } else { [System.Drawing.FontStyle]::Regular }
    $label.Font = New-Object System.Drawing.Font('Segoe UI', $size, $style)
    $page.Controls.Add($label)
    return $label
}

$pageWelcome = New-PagePanel
New-PageLabel $pageWelcome 'Your reflections stay on this device.' 0 10 650 34 18 $true | Out-Null
New-PageLabel $pageWelcome 'Reflecta combines private local AI with structured reflection to help you explore questions, decisions, and personal patterns.' 0 58 630 55 11 $false $muted | Out-Null
$welcomeCard = New-Object System.Windows.Forms.Panel
$welcomeCard.Location = New-Object System.Drawing.Point(0, 137)
$welcomeCard.Size = New-Object System.Drawing.Size(650, 111)
$welcomeCard.BackColor = $panelColor
$pageWelcome.Controls.Add($welcomeCard)
New-PageLabel $welcomeCard 'INCLUDED' 20 15 180 20 9 $true $cyan | Out-Null
New-PageLabel $welcomeCard 'Qwen3 8B + Qwen2.5 7B   ·   Automatic GPU + CPU   ·   English' 20 47 610 30 10 $false $ink | Out-Null
New-PageLabel $pageWelcome 'Setup will install the app for your Windows account. You can choose its location on the next page.' 0 271 650 35 9 $false $muted | Out-Null

$pageOptions = New-PagePanel
$pageOptions.Visible = $false
New-PageLabel $pageOptions 'Choose your setup options' 0 8 650 32 18 $true | Out-Null
New-PageLabel $pageOptions 'Choose where Reflecta should be installed.' 0 45 650 22 10 $false $muted | Out-Null
$pathBox = New-Object System.Windows.Forms.TextBox
$pathBox.Text = $InstallDirectory
$pathBox.Location = New-Object System.Drawing.Point(0, 80)
$pathBox.Size = New-Object System.Drawing.Size(520, 30)
$pathBox.BackColor = $panelColor
$pathBox.ForeColor = $ink
$pathBox.BorderStyle = 'FixedSingle'
$pathBox.Font = New-Object System.Drawing.Font('Segoe UI', 10)
$pageOptions.Controls.Add($pathBox)
$browseButton = New-Object System.Windows.Forms.Button
$browseButton.Text = 'Browse…'
$browseButton.Location = New-Object System.Drawing.Point(535, 78)
$browseButton.Size = New-Object System.Drawing.Size(115, 34)
$browseButton.FlatStyle = 'Flat'
$browseButton.BackColor = $panelColor
$browseButton.ForeColor = $ink
$pageOptions.Controls.Add($browseButton)

$shortcutCheck = New-Object System.Windows.Forms.CheckBox
$shortcutCheck.Text = 'Create a desktop shortcut'
$shortcutCheck.Checked = $true
$shortcutCheck.Location = New-Object System.Drawing.Point(0, 133)
$shortcutCheck.Size = New-Object System.Drawing.Size(340, 27)
$shortcutCheck.ForeColor = $ink
$shortcutCheck.Checked = $true
$pageOptions.Controls.Add($shortcutCheck)
New-PageLabel $pageOptions 'Both models are bundled (about 9.9 GB total) and shared with Ollama projects.' 0 172 630 28 9 $false $muted | Out-Null
$launchCheck = New-Object System.Windows.Forms.CheckBox
$launchCheck.Text = 'Launch Reflecta when setup finishes'
$launchCheck.Checked = $true
$launchCheck.Location = New-Object System.Drawing.Point(0, 238)
$launchCheck.Size = New-Object System.Drawing.Size(440, 27)
$launchCheck.ForeColor = $ink
$pageOptions.Controls.Add($launchCheck)
New-PageLabel $pageOptions 'You can change these choices later by running setup again.' 0 277 650 23 9 $false $muted | Out-Null

$pageProgress = New-PagePanel
$pageProgress.Visible = $false
New-PageLabel $pageProgress 'Setting up your local reflection space' 0 12 650 34 18 $true | Out-Null
$progressText = New-PageLabel $pageProgress 'Preparing installation…' 0 61 650 26 10 $false $muted
$progress = New-Object System.Windows.Forms.ProgressBar
$progress.Location = New-Object System.Drawing.Point(0, 101)
$progress.Size = New-Object System.Drawing.Size(650, 12)
$progress.Style = 'Marquee'
$progress.MarqueeAnimationSpeed = 24
$pageProgress.Controls.Add($progress)
$progressDetails = New-Object System.Windows.Forms.TextBox
$progressDetails.Location = New-Object System.Drawing.Point(0, 138)
$progressDetails.Size = New-Object System.Drawing.Size(650, 135)
$progressDetails.Multiline = $true
$progressDetails.ReadOnly = $true
$progressDetails.ScrollBars = 'Vertical'
$progressDetails.BackColor = $panelColor
$progressDetails.ForeColor = $muted
$progressDetails.BorderStyle = 'None'
$progressDetails.Font = New-Object System.Drawing.Font('Segoe UI', 9)
$pageProgress.Controls.Add($progressDetails)

$pageComplete = New-PagePanel
$pageComplete.Visible = $false
$completeTitle = New-PageLabel $pageComplete 'Reflecta is ready.' 0 16 650 38 20 $true $cyan
$completeText = New-PageLabel $pageComplete 'The app is installed and ready to launch from your desktop.' 0 65 650 42 11 $false $muted
$launchDone = New-Object System.Windows.Forms.CheckBox
$launchDone.Text = 'Open Reflecta now'
$launchDone.Checked = $true
$launchDone.Location = New-Object System.Drawing.Point(0, 125)
$launchDone.Size = New-Object System.Drawing.Size(400, 28)
$launchDone.ForeColor = $ink
$pageComplete.Controls.Add($launchDone)
$errorDetails = New-Object System.Windows.Forms.TextBox
$errorDetails.Location = New-Object System.Drawing.Point(0, 165)
$errorDetails.Size = New-Object System.Drawing.Size(650, 115)
$errorDetails.Multiline = $true
$errorDetails.ReadOnly = $true
$errorDetails.ScrollBars = 'Vertical'
$errorDetails.Visible = $false
$errorDetails.BackColor = $panelColor
$errorDetails.ForeColor = [System.Drawing.Color]::FromArgb(252, 165, 165)
$errorDetails.BorderStyle = 'None'
$errorDetails.Font = New-Object System.Drawing.Font('Segoe UI', 9)
$pageComplete.Controls.Add($errorDetails)

$footer = New-Object System.Windows.Forms.Panel
$footer.Location = New-Object System.Drawing.Point(0, 482)
$footer.Size = New-Object System.Drawing.Size(744, 70)
$footer.BackColor = [System.Drawing.Color]::FromArgb(9, 16, 29)
$form.Controls.Add($footer)
$footerNote = New-Object System.Windows.Forms.Label
$footerNote.Text = 'LOCAL AI  ·  PRIVATE BY DESIGN'
$footerNote.Location = New-Object System.Drawing.Point(36, 26)
$footerNote.Size = New-Object System.Drawing.Size(360, 22)
$footerNote.ForeColor = $muted
$footerNote.Font = New-Object System.Drawing.Font('Segoe UI', 8)
$footer.Controls.Add($footerNote)

function New-FooterButton([string]$text, [int]$x, [System.Drawing.Color]$back, [System.Drawing.Color]$fore) {
    $button = New-Object System.Windows.Forms.Button
    $button.Text = $text
    $button.Location = New-Object System.Drawing.Point($x, 16)
    $button.Size = New-Object System.Drawing.Size(118, 38)
    $button.FlatStyle = 'Flat'
    $button.FlatAppearance.BorderSize = 0
    $button.BackColor = $back
    $button.ForeColor = $fore
    $button.Font = New-Object System.Drawing.Font('Segoe UI Semibold', 9)
    $footer.Controls.Add($button)
    return $button
}

$backButton = New-FooterButton 'Back' 424 $panelColor $ink
$nextButton = New-FooterButton 'Continue' 552 $cyan $navy
$installButton = New-FooterButton 'Install' 552 $cyan $navy
$installButton.Visible = $false
$finishButton = New-FooterButton 'Finish' 552 $cyan $navy
$finishButton.Visible = $false
$backButton.Visible = $false

function Set-InstallerPage([string]$pageName) {
    $pageWelcome.Visible = $pageName -eq 'Welcome'
    $pageOptions.Visible = $pageName -eq 'Options'
    $pageProgress.Visible = $pageName -eq 'Progress'
    $pageComplete.Visible = $pageName -eq 'Complete'
    $heading.Text = switch ($pageName) {
        'Welcome' { 'A clearer space to think.' }
        'Options' { 'Make it yours.' }
        'Progress' { 'Getting everything ready.' }
        'Complete' { if ($state.Success) { 'Reflecta is ready.' } else { 'Setup needs attention.' } }
    }
    $stepLabel.Text = switch ($pageName) {
        'Welcome' { 'WELCOME  ·  1 OF 3' }
        'Options' { 'OPTIONS  ·  2 OF 3' }
        'Progress' { 'INSTALLING  ·  3 OF 3' }
        'Complete' { if ($state.Success) { 'COMPLETE' } else { 'INSTALLATION ISSUE' } }
    }
    $backButton.Visible = $pageName -eq 'Options'
    $nextButton.Visible = $pageName -eq 'Welcome'
    $installButton.Visible = $pageName -eq 'Options'
    $finishButton.Visible = $pageName -eq 'Complete'
    $footerNote.Text = if ($pageName -eq 'Progress') { 'PLEASE KEEP THIS WINDOW OPEN WHILE SETUP RUNS' } else { 'LOCAL AI  ·  PRIVATE BY DESIGN' }
}

$browseButton.Add_Click({
    $dialog = New-Object System.Windows.Forms.FolderBrowserDialog
    $dialog.Description = 'Choose a folder for Reflecta.'
    $dialog.SelectedPath = $pathBox.Text
    $dialog.ShowNewFolderButton = $true
    if ($dialog.ShowDialog($form) -eq [System.Windows.Forms.DialogResult]::OK) { $pathBox.Text = $dialog.SelectedPath }
})
$nextButton.Add_Click({ Set-InstallerPage 'Options' })
$backButton.Add_Click({ Set-InstallerPage 'Welcome' })

$timer = New-Object System.Windows.Forms.Timer
$timer.Interval = 900
$timer.Add_Tick({
    if (Test-Path -LiteralPath $state.LogPath) {
        $steps = @(Get-Content -LiteralPath $state.LogPath -Tail 80 | Where-Object { $_ -like 'STEP:*' } | Select-Object -Last 5)
        if ($steps.Count) {
            $progressText.Text = $steps[-1].Substring(5).Trim() + '…'
            $progressDetails.Lines = $steps | ForEach-Object { $_.Substring(5).Trim() }
        }
    }
    if ($state.Process -and $state.Process.HasExited) {
        $timer.Stop()
        $progress.Style = 'Blocks'
        $state.Success = $state.Process.ExitCode -eq 0
        Set-InstallerPage 'Complete'
        if ($state.Success) {
            $completeText.Text = "Installed in $($state.InstallPath). Use the desktop shortcut or choose Open Reflecta now."
            $launchDone.Checked = $state.LaunchAfter
            $launchDone.Visible = $state.LaunchAfter
        } else {
            $completeTitle.Text = 'Setup could not finish.'
            $completeTitle.ForeColor = [System.Drawing.Color]::FromArgb(252, 165, 165)
            $completeText.Text = 'Review the setup details below, then run setup again after fixing the issue.'
            $launchDone.Visible = $false
            $errorDetails.Visible = $true
            if (Test-Path -LiteralPath $state.LogPath) { $errorDetails.Lines = @(Get-Content -LiteralPath $state.LogPath -Tail 18) }
        }
        $state.Process.Dispose()
    }
})

$installButton.Add_Click({
    if ([string]::IsNullOrWhiteSpace($pathBox.Text)) {
        [System.Windows.Forms.MessageBox]::Show('Choose an installation folder.', 'Reflecta Setup', 'OK', 'Warning') | Out-Null
        return
    }
    if (-not [System.IO.Path]::IsPathRooted($pathBox.Text.Trim())) {
        [System.Windows.Forms.MessageBox]::Show('Choose an absolute folder path, such as C:\Users\You\Apps\Reflecta.', 'Reflecta Setup', 'OK', 'Warning') | Out-Null
        return
    }
    try { $fullPath = [System.IO.Path]::GetFullPath($pathBox.Text.Trim()) } catch {
        [System.Windows.Forms.MessageBox]::Show('Enter a valid installation folder.', 'Reflecta Setup', 'OK', 'Warning') | Out-Null
        return
    }
    if (-not [System.IO.Path]::IsPathRooted($fullPath) -or $fullPath.TrimEnd('\').Length -le 3) {
        [System.Windows.Forms.MessageBox]::Show('Choose a folder inside a drive, such as C:\Users\You\Apps\Reflecta.', 'Reflecta Setup', 'OK', 'Warning') | Out-Null
        return
    }
    if ((Test-Path -LiteralPath $fullPath) -and @(Get-ChildItem -LiteralPath $fullPath -Force -ErrorAction SilentlyContinue).Count -gt 0) {
        $answer = [System.Windows.Forms.MessageBox]::Show('This folder already contains files. Reflecta setup may replace files with matching names. Continue?', 'Use existing folder', 'YesNo', 'Warning')
        if ($answer -ne [System.Windows.Forms.DialogResult]::Yes) { return }
    }

    $state.InstallPath = $fullPath
    $state.LaunchAfter = $launchCheck.Checked
    $state.LogPath = Join-Path $env:TEMP ('Reflecta-Setup-' + [guid]::NewGuid().ToString('N') + '.log')
    $arguments = '-NoProfile -ExecutionPolicy Bypass -File "{0}" -InstallDirectory "{1}" -LogPath "{2}"' -f $corePath, $fullPath, $state.LogPath
    if ($shortcutCheck.Checked) { $arguments += ' -CreateDesktopShortcut' }
    try {
        $state.Process = Start-Process -FilePath (Join-Path $PSHOME 'powershell.exe') -ArgumentList $arguments -PassThru -WindowStyle Hidden
    } catch {
        [System.Windows.Forms.MessageBox]::Show("Could not start setup: $($_.Exception.Message)", 'Reflecta Setup', 'OK', 'Error') | Out-Null
        return
    }
    $progress.Style = 'Marquee'
    Set-InstallerPage 'Progress'
    $timer.Start()
})

$finishButton.Add_Click({
    if ($state.Success -and $launchDone.Checked) {
        $launcher = Join-Path $state.InstallPath 'Start-Reflecta.cmd'
        if (Test-Path -LiteralPath $launcher) { Start-Process -FilePath $launcher -WorkingDirectory $state.InstallPath }
    }
    $form.Close()
})

$form.Add_Shown({ Set-InstallerPage 'Welcome' })
[void]$form.ShowDialog()
