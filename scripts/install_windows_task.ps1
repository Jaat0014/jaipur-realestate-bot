<#
.SYNOPSIS
Registers a free Windows Scheduled Task to run the Jaipur Real Estate bot every 75 minutes.
Useful if you want to run locally on Windows instead of GitHub Actions.
#>
param(
    [string]$TaskName = "JaipurRealEstateTelegramBot",
    [int]$IntervalMinutes = 75
)

$RepoRoot = Split-Path -Parent $PSScriptRoot
$PythonExe = (Get-Command python -ErrorAction Stop).Source
$MainPy = Join-Path $RepoRoot "main.py"

$Action = New-ScheduledTaskAction -Execute $PythonExe -Argument "`"$MainPy`"" -WorkingDirectory $RepoRoot
$Trigger = New-ScheduledTaskTrigger -Once -At (Get-Date).AddMinutes(2) -RepetitionInterval (New-TimeSpan -Minutes $IntervalMinutes)
$Settings = New-ScheduledTaskSettingsSet -StartWhenAvailable -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries

Register-ScheduledTask -TaskName $TaskName -Action $Action -Trigger $Trigger -Settings $Settings -Force
Write-Host "Scheduled task '$TaskName' registered (runs every $IntervalMinutes minutes)."
