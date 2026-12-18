<#
.SYNOPSIS
PowerShell runner for standalone skill repository tst-root-cause-systematic-debugging.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/tst-root-cause-systematic-debugging'
)

$ErrorActionPreference = 'Stop'
$SkillId = '101'
$SkillSlug = 'tst-root-cause-systematic-debugging'
$RepoUrl = 'https://github.com/vbc-official/tst-root-cause-systematic-debugging.git'

$RequiredInputs = @(
    @{ Field = 'Failure Symptom'; Detail = 'Exact error message, stack trace, HTTP status, or incorrect output observed.' },
    @{ Field = 'Reproduction Context'; Detail = 'Environment, commit SHA, OS/runtime versions, feature flags, and input payload.' },
    @{ Field = 'Recent Changes'; Detail = 'Recent commits, dependency updates, config changes, or schema migrations near the failure window.' },
    @{ Field = 'Logs and Traces'; Detail = 'Relevant structured logs, distributed trace IDs, or core dumps from the failing run.' }
)
$Checklist = @(
    'Documented root-cause statement linking symptom to the exact faulty assumption or invariant.',
    'Minimal deterministic regression test that fails before the fix and passes after.',
    'Clean diff containing only the targeted fix without leftover debug logging.',
    'Full relevant test suite passing after the final edit.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Systematic Root-Cause Debugging Before Writing Any Fix'
            Category = 'Testing, Debugging & Quality'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
