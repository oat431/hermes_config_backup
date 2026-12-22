<#
Puts one soul with its skills and slash commands into an EXISTING, fresh Hermes profile.
Which skills: everything its routing table, its hats and its slash commands name.

  hermes profile create manager --no-skills
  .\install_soul.ps1 manager            shows what it would copy
  .\install_soul.ps1 manager -Apply     copies it

It never overwrites a skill. The SOUL.md that is there is kept as SOUL.md.before-v2.
Tool servers and settings are not touched. The main soul has its own steps in Hermes-Setup-Install.md.
#>
param(
  [Parameter(Mandatory = $true)][ValidateSet("manager", "designer", "worker", "auditor", "operator", "selfhood", "praeceptor", "artificium", "sanctuarium")][string]$Name,
  [switch]$Apply,
  [string]$HermesHome = $(if ($env:HERMES_HOME) { $env:HERMES_HOME } else { "$env:LOCALAPPDATA\hermes" })
)
$ErrorActionPreference = "Stop"
$repo = (Resolve-Path "$PSScriptRoot\..\..").Path
$target = "$HermesHome\profiles\$Name"
if (-not (Test-Path $target)) { Write-Host "No profile '$Name'. First: hermes profile create $Name --no-skills"; exit 1 }

$soul = (Get-ChildItem "$repo\souls" -Recurse -Filter "$Name-soul.md").FullName
$text = (Get-Content $soul -Raw -Encoding UTF8) + (Get-Content "$repo\agent-knowledge-base\$Name\01_skill-routing.md" -Raw -Encoding UTF8)
$names = @([regex]::Matches($text, '`([a-z][a-z0-9-]+)`') | ForEach-Object { $_.Groups[1].Value })
$bundles = @(Get-ChildItem "$repo\skills\bundles\$Name\*.yaml" -ErrorAction SilentlyContinue)
foreach ($b in $bundles) { $names += [regex]::Matches((Get-Content $b.FullName -Raw), '(?m)^  - ([a-z0-9-]+)\s*$') | ForEach-Object { $_.Groups[1].Value } }

# Names in the text that are no skills (other souls, for example) drop out here.
$skills = @(Get-ChildItem "$repo\skills" -Recurse -Filter SKILL.md | ForEach-Object { $_.Directory } | Where-Object { $names -contains $_.Name } | Sort-Object Name)
$there = @(Get-ChildItem "$target\skills" -Recurse -Filter SKILL.md -ErrorAction SilentlyContinue | ForEach-Object { $_.Directory.Name })
$clash = @($skills | Where-Object { $there -contains $_.Name } | ForEach-Object { $_.Name })
if ($clash.Count) { Write-Host "Already in the profile: $($clash -join ', '). Nothing was changed. Compare them first."; exit 1 }

Write-Host "$Name -> $target"
Write-Host "$($skills.Count) skills: $(($skills | ForEach-Object { $_.Name }) -join ', ')"
Write-Host "$($bundles.Count) slash commands: $(($bundles | ForEach-Object { '/' + $_.BaseName }) -join ' ')"
if (-not $Apply) { Write-Host "Only looked. Add -Apply to copy."; exit 0 }

foreach ($s in $skills) {
  $dir = "$target\skills\$($s.Parent.Name)"
  New-Item -ItemType Directory -Force $dir | Out-Null
  Copy-Item -Recurse $s.FullName "$dir\$($s.Name)"
}
if ($bundles.Count) {
  New-Item -ItemType Directory -Force "$target\skill-bundles" | Out-Null
  $bundles | Copy-Item -Destination "$target\skill-bundles\"
}
if ((Test-Path "$target\SOUL.md") -and -not (Test-Path "$target\SOUL.md.before-v2")) { Copy-Item "$target\SOUL.md" "$target\SOUL.md.before-v2" }
Copy-Item -Force $soul "$target\SOUL.md"
Write-Host "Copied. Open a new chat in this profile."
