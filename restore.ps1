param(
    [string]$Snapshot = ""
)

$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $MyInvocation.MyCommand.Path
$storage = Join-Path $root ".codex-safe\snapshots"

if (-not (Test-Path $storage)) {
    Write-Error "Nenhum snapshot encontrado."
}

if ([string]::IsNullOrWhiteSpace($Snapshot)) {
    $latest = Get-ChildItem -Path $storage -Directory | Sort-Object Name -Descending | Select-Object -First 1
    if (-not $latest) {
        Write-Error "Nenhum snapshot disponível para restaurar."
    }
    $snapshotPath = $latest.FullName
} else {
    $snapshotPath = Join-Path $storage $Snapshot
    if (-not (Test-Path $snapshotPath)) {
        Write-Error "Snapshot '$Snapshot' não encontrado em $storage"
    }
}

$restoreRoot = Join-Path $root ".codex-safe\restored"
$restoreDir = Join-Path $restoreRoot (Split-Path $snapshotPath -Leaf)
New-Item -ItemType Directory -Path $restoreDir -Force | Out-Null

$items = Get-ChildItem -Path $snapshotPath -Force
foreach ($item in $items) {
    Copy-Item -Path $item.FullName -Destination $restoreDir -Recurse -Force
}

Write-Output "Snapshot restaurado em: $restoreDir"
Write-Output "Se quiser aplicar manualmente no projeto, copie os arquivos de $restoreDir para a raiz."
