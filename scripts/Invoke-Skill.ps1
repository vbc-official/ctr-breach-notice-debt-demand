<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-breach-notice-debt-demand.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-breach-notice-debt-demand'
)

$ErrorActionPreference = 'Stop'
$SkillId = '122'
$SkillSlug = 'ctr-breach-notice-debt-demand'
$RepoUrl = 'https://github.com/vbc-official/ctr-breach-notice-debt-demand.git'

$RequiredInputs = @(
    @{ Field = 'Thông tin Hai Bên & Hợp đồng'; Detail = 'Tên pháp nhân, số hợp đồng, số hóa đơn quá hạn, ngày đến hạn thanh toán.' },
    @{ Field = 'Số tiền nợ & Lãi chậm trả'; Detail = 'Nợ gốc quá hạn, số ngày quá hạn, lãi suất chậm trả theo hợp đồng (hoặc theo LTM/BLDS).' },
    @{ Field = 'Cấp độ văn bản cần soạn'; Detail = 'Cấp độ 1 (Nhắc nợ nhẹ nhàng), Cấp độ 2 (Cảnh báo chế tài), hay Cấp độ 3 (Thông báo cuối cùng trước khởi kiện).' },
    @{ Field = 'Biện pháp chế tài áp dụng'; Detail = 'Tạm ngừng giao hàng/khóa tài khoản SaaS, tính lãi phạt, yêu cầu ký lịch trả nợ, hoặc chấm dứt hợp đồng.' },
    @{ Field = 'Thời hạn chót (Deadline)'; Detail = 'Số ngày hoặc ngày cụ thể buộc đối tác phải thanh toán/khắc phục.' }
)
$Checklist = @(
    'Bộ 03 Công văn thu hồi công nợ quá hạn (Cấp độ 1, 2, 3) chuẩn thể thức NĐ 30/2020/NĐ-CP.',
    'Bảng kê chi tiết hóa đơn quá hạn và công thức tạm tính lãi chậm trả.',
    'Viện dẫn chính xác điều khoản hợp đồng và căn cứ Luật Thương mại 2005 / BLDS 2015.',
    'Hướng dẫn tống đạt qua chuyển phát nhanh có báo phát + email để làm chứng cứ khởi kiện.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn Thông báo vi phạm và Công văn thu hồi công nợ quá hạn 3 cấp độ'
            Category = 'Hợp đồng B2B & Hành chính Nghị định 30/2020'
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
