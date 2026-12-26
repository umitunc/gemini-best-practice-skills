<#
.SYNOPSIS
  One-step installer for the gemini-best-practice-skills Google Antigravity plugin.
.DESCRIPTION
  Works both from a local repository clone (`.\install.ps1`) and as a zero-clone
  remote one-liner (`irm https://raw.githubusercontent.com/umitunc/gemini-best-practice-skills/main/install.ps1 | iex`).
  Never modifies ~/.gemini/config/config.json and requires zero Administrator privileges.
#>
[CmdletBinding()]
param(
    [switch]$WithGlobalConstitution,
    [switch]$Uninstall,
    [switch]$DryRun,
    [string]$GeminiHome = (Join-Path $HOME ".gemini"),
    [string]$RepoUrl = "https://github.com/umitunc/gemini-best-practice-skills.git",
    [string]$ArchiveUrl = "https://github.com/umitunc/gemini-best-practice-skills/archive/refs/heads/main.zip"
)

$ErrorActionPreference = "Stop"
[Net.ServicePointManager]::SecurityProtocol = [Net.SecurityProtocolType]::Tls12

if ($env:GBPS_WITH_GLOBAL_CONSTITUTION -eq "1") { $WithGlobalConstitution = $true }
if ($env:GBPS_DRY_RUN -eq "1") { $DryRun = $true }
if ($env:GBPS_UNINSTALL -eq "1") { $Uninstall = $true }

$PluginName = "gemini-best-practice-skills"
$TempDir = $null

function Invoke-PythonInstaller {
    param([string]$SourceDir)
    $pyCmd = $null
    foreach ($candidate in @("python", "py")) {
        if (Get-Command $candidate -ErrorAction SilentlyContinue) {
            $pyCmd = $candidate
            break
        }
    }
    if (-not $pyCmd) {
        return $false
    }

    $scriptArgs = @((Join-Path $SourceDir "scripts\install_plugin.py"), "--source", $SourceDir, "--gemini-home", $GeminiHome)
    if ($WithGlobalConstitution) { $scriptArgs += "--with-global-constitution" }
    if ($Uninstall) { $scriptArgs += "--uninstall" }
    if ($DryRun) { $scriptArgs += "--dry-run" }

    if ($pyCmd -eq "py") {
        & py -3 @scriptArgs | Out-Host
    } else {
        & python @scriptArgs | Out-Host
    }
    if ($LASTEXITCODE -ne 0) {
        throw "install_plugin.py exited with code $LASTEXITCODE"
    }
    return $true
}

try {
    if ($Uninstall) {
        $targetDir = Join-Path $GeminiHome "config\plugins\$PluginName"
        if ($DryRun) {
            Write-Host "[DRY-RUN] Would remove $targetDir"
            return
        }
        if (Test-Path $targetDir) {
            Remove-Item -Recurse -Force $targetDir
            Write-Host "Removed $PluginName from $targetDir"
        } else {
            Write-Host "$PluginName is not installed at $targetDir"
        }
        return
    }

    $LocalRoot = if ($PSScriptRoot) { $PSScriptRoot } else { "" }
    $SourceRoot = $null

    if ($LocalRoot -and (Test-Path (Join-Path $LocalRoot "plugin.json"))) {
        $SourceRoot = $LocalRoot
    } else {
        $TempDir = Join-Path ([System.IO.Path]::GetTempPath()) ("gbps-" + [System.Guid]::NewGuid().ToString("N"))
        New-Item -ItemType Directory -Force -Path $TempDir | Out-Null

        if (Get-Command git -ErrorAction SilentlyContinue) {
            Write-Host "Fetching $PluginName via git..."
            git clone --depth 1 --quiet $RepoUrl (Join-Path $TempDir "repo")
            if ($LASTEXITCODE -ne 0) { throw "git clone failed." }
            $SourceRoot = Join-Path $TempDir "repo"
        } else {
            Write-Host "Fetching $PluginName HTTPS archive..."
            $zipPath = Join-Path $TempDir "repo.zip"
            Invoke-WebRequest -Uri $ArchiveUrl -OutFile $zipPath -UseBasicParsing
            Expand-Archive -Path $zipPath -DestinationPath $TempDir -Force
            $extracted = Get-ChildItem -Path $TempDir -Directory | Where-Object { Test-Path (Join-Path $_.FullName "plugin.json") } | Select-Object -First 1
            if (-not $extracted) { throw "Downloaded archive did not contain plugin.json." }
            $SourceRoot = $extracted.FullName
        }
    }

    if (-not (Invoke-PythonInstaller -SourceDir $SourceRoot)) {
        $pluginsRoot = Join-Path $GeminiHome "config\plugins"
        $targetDir = Join-Path $pluginsRoot $PluginName
        if ($DryRun) {
            Write-Host "[DRY-RUN] Would install $PluginName -> $targetDir"
            return
        }
        New-Item -ItemType Directory -Force -Path $pluginsRoot | Out-Null
        if (Test-Path $targetDir) { Remove-Item -Recurse -Force $targetDir }
        New-Item -ItemType Directory -Force -Path $targetDir | Out-Null
        foreach ($item in @("plugin.json","hooks.json","LICENSE","README.md","CONSTITUTION.md","PLAYBOOK.md","SECURITY.md","CHANGELOG.md","assets","rules","skills","scripts","templates","workflows")) {
            $srcPath = Join-Path $SourceRoot $item
            if (Test-Path $srcPath) {
                Copy-Item -Path $srcPath -Destination (Join-Path $targetDir $item) -Recurse -Force
            }
        }
        Write-Host "Installed $PluginName -> $targetDir"
        Write-Host "Manage in Antigravity: customization://$PluginName"
    }
} finally {
    if ($TempDir -and (Test-Path $TempDir)) {
        Remove-Item -Recurse -Force $TempDir -ErrorAction SilentlyContinue
    }
}
