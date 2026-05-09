# Run from repo root in PowerShell:
#   cd "C:\Users\Dunamis\Documents\Repos\Company Web\Company Web"
#   .\commit-phase-0.ps1

$ErrorActionPreference = "Stop"

Write-Host "Current branch:"
git branch --show-current

Write-Host "`nStaging changes..."
git add -A

Write-Host "`nDiff summary:"
git diff --cached --stat

Write-Host "`nCommitting..."
git commit -m "feat(phase-0): design audit + asset inventory

Capture design tokens (colors, typography, radii, shadows) from
s-core.co.kr across 5 representative pages. Inventory 20 UI patterns
and prioritize 13 components for the PoC. Document reusable assets
(brand, photos, key facts) and identify 6 improvement points vs the
existing site to use as differentiators in the Phase 4 demo.

Inputs to Phase 1 (design system in code):
- design-audit/tokens.json
- design-audit/components.md
- design-audit/assets-manifest.md"

Write-Host "`nDone. Latest commits:"
git log --oneline -5
