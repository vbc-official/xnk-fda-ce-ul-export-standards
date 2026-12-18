<#
.SYNOPSIS
PowerShell runner for standalone skill repository xnk-fda-ce-ul-export-standards.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/xnk-fda-ce-ul-export-standards'
)

$ErrorActionPreference = 'Stop'
$SkillId = '271'
$SkillSlug = 'xnk-fda-ce-ul-export-standards'
$RepoUrl = 'https://github.com/vbc-official/xnk-fda-ce-ul-export-standards.git'

$RequiredInputs = @(
    @{ Field = 'Nhóm sản phẩm xuất khẩu'; Detail = 'Thực phẩm, mỹ phẩm, thiết bị y tế, thiết bị điện/điện tử, hay máy móc công nghiệp.' },
    @{ Field = 'Thành phần & Thông số kỹ thuật'; Detail = 'Bảng thành phần (Ingredients), sơ đồ mạch điện, vật liệu tiếp xúc, điện áp sử dụng.' },
    @{ Field = 'Thị trường mục tiêu'; Detail = 'Hoa Kỳ (FDA/FCC/UL) hay Liên minh Châu Âu (CE/RoHS/REACH).' },
    @{ Field = 'Kênh phân phối & Nhãn mác dự kiến'; Detail = 'Bán B2B truyền thống hay bán lẻ/Amazon (để xác định yêu cầu nhãn cảnh báo và đại diện tại nước sở tại).' }
)
$Checklist = @(
    'Ma trận tiêu chuẩn kỹ thuật bắt buộc theo sản phẩm và thị trường (Mỹ vs EU).',
    'Lộ trình đăng ký FDA, US Agent và quy trình khai Prior Notice cho từng lô hàng.',
    'Danh mục tài liệu cần có trong Hồ sơ kỹ thuật (Technical File) và mẫu Declaration of Conformity (CE).',
    'Checklist kiểm tra nhãn bao bì xuất khẩu đạt chuẩn FDA/EU.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Chuẩn bị tiêu chuẩn kỹ thuật FDA, CE, UL đưa hàng vào thị trường Mỹ/EU'
            Category = 'Xuất Nhập Khẩu, Hải quan & Logistics'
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
