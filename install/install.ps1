<#
.SYNOPSIS
    BA Copilot Pro v2.2 — Cross-Agent Skill Installer (Windows PowerShell 5.1 & 7+)
.DESCRIPTION
    Installs ba-copilot-pro and ba-career-coach into one or more AI Agent skill directories
    (Universal .agents, Claude Code, OpenAI Codex, Cursor, GitHub Copilot, Antigravity/Gemini CLI, OpenCode)
    at either global user level or project level, excluding __pycache__ / *.pyc artifacts.
.EXAMPLE
    .\install\install.ps1
.EXAMPLE
    .\install\install.ps1 -Target detect -Link
.EXAMPLE
    .\install\install.ps1 -Target claude
.EXAMPLE
    .\install\install.ps1 -Project "C:\Work\my-repo"
#>

[CmdletBinding()]
param(
    [ValidateSet("agents", "claude", "codex", "cursor", "copilot", "gemini", "opencode", "detect", "all")]
    [string]$Target = "agents",

    [string]$Project = "",

    [ValidateSet("", "ba-copilot-pro", "ba-career-coach")]
    [string]$Only = "",

    [switch]$Link,

    [switch]$Uninstall
)

$ErrorActionPreference = "Stop"

$RepoRoot  = (Resolve-Path (Join-Path $PSScriptRoot "..")).Path
$SkillsSrc = Join-Path $RepoRoot "skills"
$HomeDir   = $env:USERPROFILE

$Skills = if ($Only) { @($Only) } else { @("ba-copilot-pro", "ba-career-coach") }
$DestDirs = New-Object System.Collections.Generic.List[string]

if ($Project) {
    switch ($Target) {
        { $_ -in @("agents", "codex", "opencode", "gemini", "detect") } { $DestDirs.Add((Join-Path $Project ".agents\skills")) }
        "claude"  { $DestDirs.Add((Join-Path $Project ".claude\skills")) }
        "cursor"  { $DestDirs.Add((Join-Path $Project ".cursor\skills")) }
        "copilot" { $DestDirs.Add((Join-Path $Project ".github\skills")) }
        "all" {
            $DestDirs.Add((Join-Path $Project ".agents\skills"))
            $DestDirs.Add((Join-Path $Project ".claude\skills"))
            $DestDirs.Add((Join-Path $Project ".cursor\skills"))
            $DestDirs.Add((Join-Path $Project ".github\skills"))
        }
    }
} else {
    switch ($Target) {
        "agents"   { $DestDirs.Add((Join-Path $HomeDir ".agents\skills")) }
        "claude"   { $DestDirs.Add((Join-Path $HomeDir ".claude\skills")) }
        "codex"    { $DestDirs.Add((Join-Path $HomeDir ".codex\skills")) }
        "cursor"   { $DestDirs.Add((Join-Path $HomeDir ".cursor\skills")) }
        "copilot"  { $DestDirs.Add((Join-Path $HomeDir ".copilot\skills")) }
        "gemini"   { $DestDirs.Add((Join-Path $HomeDir ".gemini\config\skills")) }
        "opencode" { $DestDirs.Add((Join-Path $HomeDir ".config\opencode\skills")) }
        "detect" {
            $DestDirs.Add((Join-Path $HomeDir ".agents\skills"))
            if (Test-Path (Join-Path $HomeDir ".claude"))          { $DestDirs.Add((Join-Path $HomeDir ".claude\skills")) }
            if (Test-Path (Join-Path $HomeDir ".codex"))           { $DestDirs.Add((Join-Path $HomeDir ".codex\skills")) }
            if (Test-Path (Join-Path $HomeDir ".cursor"))          { $DestDirs.Add((Join-Path $HomeDir ".cursor\skills")) }
            if (Test-Path (Join-Path $HomeDir ".copilot"))         { $DestDirs.Add((Join-Path $HomeDir ".copilot\skills")) }
            if (Test-Path (Join-Path $HomeDir ".gemini"))          { $DestDirs.Add((Join-Path $HomeDir ".gemini\config\skills")) }
            if (Test-Path (Join-Path $HomeDir ".config\opencode")) { $DestDirs.Add((Join-Path $HomeDir ".config\opencode\skills")) }
            elseif (Test-Path (Join-Path $HomeDir ".opencode"))    { $DestDirs.Add((Join-Path $HomeDir ".opencode\skills")) }
        }
        "all" {
            $DestDirs.Add((Join-Path $HomeDir ".agents\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".claude\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".codex\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".cursor\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".copilot\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".gemini\config\skills"))
            $DestDirs.Add((Join-Path $HomeDir ".config\opencode\skills"))
        }
    }
}

function Remove-SkillPath([string]$PathToRemove) {
    if (Test-Path -LiteralPath $PathToRemove) {
        $item = Get-Item -LiteralPath $PathToRemove -Force
        if ($item.Attributes -band [System.IO.FileAttributes]::ReparsePoint) {
            [System.IO.Directory]::Delete($PathToRemove)
        } else {
            Remove-Item -LiteralPath $PathToRemove -Recurse -Force
        }
    }
}

foreach ($destRoot in $DestDirs) {
    if ($Uninstall) {
        foreach ($skill in $Skills) {
            $dst = Join-Path $destRoot $skill
            if (Test-Path -LiteralPath $dst) {
                Remove-SkillPath $dst
                Write-Output "[REMOVED] $dst"
            } else {
                Write-Output "[SKIP]    $dst (not found)"
            }
        }
        continue
    }

    if (-not (Test-Path -LiteralPath $destRoot)) {
        New-Item -ItemType Directory -Force -Path $destRoot | Out-Null
    }

    foreach ($skill in $Skills) {
        $src = Join-Path $SkillsSrc $skill
        $dst = Join-Path $destRoot $skill
        if (-not (Test-Path -LiteralPath $src)) {
            throw "Missing source directory: $src"
        }

        Remove-SkillPath $dst
        if ($Link) {
            New-Item -ItemType Junction -Path $dst -Target $src | Out-Null
            Write-Output "[LINKED]  $dst -> $src"
        } else {
            Copy-Item -Recurse -Force -Path $src -Destination $dst
            # Strip any local Python bytecode caches
            Get-ChildItem -Path $dst -Recurse -Force -Directory -Filter "__pycache__" -ErrorAction SilentlyContinue |
                Remove-Item -Recurse -Force -ErrorAction SilentlyContinue
            Get-ChildItem -Path $dst -Recurse -Force -File -Filter "*.pyc" -ErrorAction SilentlyContinue |
                Remove-Item -Force -ErrorAction SilentlyContinue
            Write-Output "[COPIED]  $dst"
        }
    }
}

Write-Output ""
if ($Uninstall) {
    Write-Output "Done. Selected BA Copilot Pro skill(s) uninstalled."
} else {
    Write-Output "Done! Installed skill(s): $($Skills -join ', ')"
    Write-Output "Open a new session in your AI agent to activate the installed skills."
}
