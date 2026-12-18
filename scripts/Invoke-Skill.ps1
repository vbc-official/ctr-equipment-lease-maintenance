<#
.SYNOPSIS
PowerShell runner for standalone skill repository ctr-equipment-lease-maintenance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/ctr-equipment-lease-maintenance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '116'
$SkillSlug = 'ctr-equipment-lease-maintenance'
$RepoUrl = 'https://github.com/vbc-official/ctr-equipment-lease-maintenance.git'

$RequiredInputs = @(
    @{ Field = 'Bên Cho Thuê & Bên Thuê'; Detail = 'Thông tin pháp nhân, địa chỉ đặt thiết bị sử dụng.' },
    @{ Field = 'Danh mục thiết bị & Giá trị'; Detail = 'Tên máy, model, số serial, năm sản xuất, tình trạng hoạt động, giá trị tài sản quy đổi để tính bồi thường.' },
    @{ Field = 'Giá thuê, Đặt cọc & Định mức'; Detail = 'Đơn giá thuê tháng/ngày, tiền đặt cọc, định mức giờ máy/bản in (nếu có) và phí vượt định mức.' },
    @{ Field = 'Dịch vụ Bảo trì & Sửa chữa'; Detail = 'Lịch bảo trì định kỳ (hàng tháng/quý), thời gian phản hồi khi máy hỏng (SLA), chi phí vật tư tiêu hao.' },
    @{ Field = 'Bảo hiểm & An toàn vận hành'; Detail = 'Trách nhiệm mua bảo hiểm thiết bị, chứng chỉ thợ vận hành, quyền kiểm tra và thu hồi thiết bị.' }
)
$Checklist = @(
    'Hợp đồng cho thuê máy móc thiết bị kèm điều khoản bảo trì định kỳ.',
    'Phụ lục Danh mục thiết bị (Serial, hiện trạng, giá trị quy đổi) và Biên bản bàn giao.',
    'Bảng phân định chi phí bảo trì tự nhiên vs lỗi vận hành và SLA khắc phục sự cố.',
    'Điều khoản bảo vệ quyền sở hữu và quyền thu hồi thiết bị khi vi phạm thanh toán.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Soạn thảo Hợp đồng cho thuê máy móc thiết bị và bảo trì định kỳ'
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
