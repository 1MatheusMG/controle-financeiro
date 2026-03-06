# Fluxo Seguro (sem Git)

## 1) Criar checkpoint antes de mexer

```powershell
powershell -ExecutionPolicy Bypass -File .\checkpoint.ps1 -Name antes-da-mudanca
```

Isso cria uma cópia do projeto em `.codex-safe/snapshots` (ignorando `.venv`).

## 2) Listar checkpoints existentes

```powershell
Get-ChildItem .\.codex-safe\snapshots
```

## 3) Restaurar o último checkpoint

```powershell
powershell -ExecutionPolicy Bypass -File .\restore.ps1
```

## 4) Restaurar um checkpoint específico

```powershell
powershell -ExecutionPolicy Bypass -File .\restore.ps1 -Snapshot 20260306-061500-antes-da-mudanca
```

A restauração vai para `.codex-safe/restored/<snapshot>` para evitar sobrescrever automaticamente.

## 5) Aplicar restauração no projeto (quando quiser)

Copie manualmente os arquivos da pasta restaurada para a raiz do projeto.

---

# Quando instalar Git (recomendado)

Depois de instalar Git, use este fluxo:

```powershell
git init
git add .
git commit -m "checkpoint inicial"
```

Antes de qualquer mudança:

```powershell
git add .
git commit -m "checkpoint: antes da mudança"
```

Para desfazer alterações não commitadas de um arquivo:

```powershell
git restore financeiro.py
```
