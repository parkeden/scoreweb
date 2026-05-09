# Run after reviewing design-system/preview.html in your browser:
#   cd "C:\Users\Dunamis\Documents\Repos\Company Web\Company Web"
#   .\commit-phase-1.ps1

$ErrorActionPreference = "Stop"

Write-Host "Current branch:"
git branch --show-current

Write-Host "`nStaging changes..."
git add -A

Write-Host "`nDiff summary:"
git diff --cached --stat

Write-Host "`nCommitting..."
git commit -m "feat(phase-1): design system + component library preview

Extract design tokens to standalone files (tokens.css, tailwind config)
for reuse in Phase 2 Astro app. Build single-file component preview
covering all 13 components needed for the 5 PoC pages.

Components implemented:
- SiteHeader (with desktop nav exposed — improvement vs original)
- FloatingCTACluster (simplified, brand-aligned)
- HeroDark / HeroImage / HeroIllustration (3 hero variants)
- BilingualSectionHeader (KR-primary + EN-primary variants)
- SidebarLabelSection wrapper
- MetricCard (replaces original metric circles, more info-dense)
- ServiceCard 3-up grid
- WhyWeDoBlock numbered
- ComparisonDiagram (rebuild AS-IS / TO-BE in inline SVG/HTML)
- Timeline (decade-grouped, redesigned)
- InsightCard 2-up
- ArticleThumbStrip 4-up
- AccordionList + ProcessFlow (careers)
- SiteFooter (with /llms.txt + /llms-full.txt links)

Typography migrated to Pretendard, scale cleaned (28.5/18.75 -> 28/20).
Brand cyan #0098C2 retained as primary accent."

Write-Host "`nDone. Latest commits:"
git log --oneline -5
