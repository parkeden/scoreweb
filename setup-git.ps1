# Run this ONCE in PowerShell from the repo root to initialize git management.
#   cd "C:\Users\Dunamis\Documents\Repos\Company Web\Company Web"
#   .\setup-git.ps1

$ErrorActionPreference = "Stop"

if (Test-Path .git) {
    Write-Host "Removing existing (broken) .git directory..."
    Remove-Item -Recurse -Force .git
}

Write-Host "Initializing git repository on branch 'main'..."
git init -b main

git config user.email "sungwoo@gmail.com"
git config user.name "Sung"

Write-Host "Creating baseline commit..."
git add -A
git commit -m "chore: baseline -- scraped S-Core content + scraper

Captures the existing scraped content tree (content/kr, content/en),
the Playwright-based crawler (scraper/), and the project README before
PoC work begins."

Write-Host "Creating working branch 'poc/llm-wiki-site'..."
git checkout -b poc/llm-wiki-site

Write-Host ""
Write-Host "Done. Current state:"
git log --oneline
git branch
