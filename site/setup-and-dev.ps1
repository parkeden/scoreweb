# Run from site/ folder. PowerShell:
#   cd "C:\Users\Dunamis\Documents\Repos\Company Web\Company Web\site"
#   .\setup-and-dev.ps1
#
# 또는 WSL 에서 동일한 효과로:
#   cd "/mnt/c/Users/Dunamis/Documents/Repos/Company Web/Company Web/site"
#   npm install
#   npm run dev

$ErrorActionPreference = "Stop"

Write-Host "1. Tailwind 의존성 추가 (필요한 경우)..."
$pkg = Get-Content package.json -Raw | ConvertFrom-Json
if (-not $pkg.dependencies."@tailwindcss/vite") {
    Write-Host "   tailwindcss + vite plugin 추가"
    npm install --save "@tailwindcss/vite@^4" "tailwindcss@^4" --no-fund --no-audit
}

Write-Host ""
Write-Host "2. 기본 의존성 install (시간 좀 걸립니다)..."
npm install --no-fund --no-audit

Write-Host ""
Write-Host "3. Astro dev server 시작..."
Write-Host "   http://localhost:4321/ 에서 확인 가능"
Write-Host "   Ctrl+C 로 중지"
Write-Host ""
npm run dev
