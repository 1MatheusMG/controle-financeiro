param(
    [string]$Name = "manual"
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$storage = Join-Path $root ".codex-safe\snapshots"
$timestamp = Get-Date -Format "yyyyMMdd-HHmmss"
$snapshotDir = Join-Path $storage ("$timestamp-$Name")

New-Item -ItemType Directory -Path $snapshotDir -Force | Out-Null

$exclude = @(".venv", ".codex-safe", "__pycache__")
$items = Get-ChildItem -Path $root -Force | Where-Object {
    $exclude -notcontains $_.Name
}

foreach ($item in $items) {
    Copy-Item -Path $item.FullName -Destination $snapshotDir -Recurse -Force
}

Write-Output "Checkpoint criado em: $snapshotDir"
