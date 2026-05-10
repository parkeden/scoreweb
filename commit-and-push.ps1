# Commit Phase 2 work + setup remote + push to parkeden/scoreweb
#
# Run from repo root:
#   cd "C:\Users\Dunamis\Documents\Repos\Company Web\Company Web"
#   .\commit-and-push.ps1

$ErrorActionPreference = "Stop"

Write-Host "=== Step 1. Confirm we're on the working branch ==="
$branch = git branch --show-current
Write-Host "current: $branch"
if ($branch -ne "poc/llm-wiki-site") {
    Write-Host "Switching to poc/llm-wiki-site"
    git checkout poc/llm-wiki-site
}

Write-Host ""
Write-Host "=== Step 2. Stage everything (sandbox debris auto-ignored via .gitignore) ==="
git add -A
git diff --cached --stat | Out-Host

Write-Host ""
Write-Host "=== Step 3. Commit Phase 2 ==="
$msg = @"
feat(phase-2): 5 PoC pages rendered with Astro 5 + Tailwind 4

Astro 5 + Tailwind 4 + Pretendard scaffolding at site/ with design
tokens carried over from design-system/tokens.css via @theme block.
All 5 PoC pages rendered, visually verified through Chrome MCP via
http://localhost:4321 (vite hot reload validation loop).

Pages built:
  / (home)                                        Variant B isometric
                                                  data-layer hero with
                                                  glowing AI core,
                                                  trust strip, all
                                                  marketing components
  /company/s-core                                 about — HeroImage,
                                                  SidebarLabel, MetricCard
                                                  4-up, sales offerings,
                                                  customer logos
  /company/history                                timeline — decade-grouped
                                                  with sticky tabs,
                                                  cyan dots/line, emphasis
                                                  flag on milestones
  /careers/career                                 careers — accordion job
                                                  categories, ProcessFlow
                                                  for new-grad/experienced,
                                                  FAQ accordion
  /management-consulting/generative-ai-platform/
    ai-ready-data-platform                        product detail —
                                                  isometric AI cube
                                                  illustration, WhyWeDo
                                                  numbered, AS-IS/TO-BE

Components built:
  src/layouts/Layout.astro              base wrapper (header/footer/CTAs)
  src/components/SiteHeader.astro       sticky white nav with logo
  src/components/SiteFooter.astro       dark footer with /llms.txt links
  src/components/FloatingCTACluster.astro  right-side fixed (book/mail/plane)

Design tokens:
  src/styles/global.css   @theme block exposes brand cyan #0098C2,
                          ink ramp, Pretendard font, shadows, layout
                          (cf. design-system/tokens.css)

Tailwind 4 configuration:
  @source directive in global.css explicitly scans .astro files.
  @source inline() safelist for utility classes that need to ship.

Setup helper:
  site/setup-and-dev.ps1   one-shot npm install + npm run dev

Sandbox debris excluded via .gitignore: .git2/, _test_workspace.txt,
.patches/ (artifacts of Claude's parallel sandbox-git mirror).
"@

git commit -m $msg
git log --oneline -8 | Out-Host

Write-Host ""
Write-Host "=== Step 4. Add remote (parkeden/scoreweb) if missing ==="
$existing = git remote 2>$null
if ($existing -notcontains "origin") {
    git remote add origin https://github.com/parkeden/scoreweb.git
    Write-Host "remote 'origin' added"
} else {
    Write-Host "remote 'origin' already configured"
    git remote -v | Out-Host
}

Write-Host ""
Write-Host "=== Step 5. Push main first ==="
git push -u origin main

Write-Host ""
Write-Host "=== Step 6. Push poc/llm-wiki-site ==="
git push -u origin poc/llm-wiki-site

Write-Host ""
Write-Host "Done. https://github.com/parkeden/scoreweb"
