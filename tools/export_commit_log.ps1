param([string]$Hw = "", [string]$Out = "", [string]$Rev = "HEAD")
# Xuất commit log UTF-8 (không BOM) cho một bài (chạy ở gốc repo, SAU commit cuối cùng).
# Dùng: powershell -ExecutionPolicy Bypass -File tools\export_commit_log.ps1                 # bài hiện tại theo tools/hw.toml (khoá hw)
#       powershell -ExecutionPolicy Bypass -File tools\export_commit_log.ps1 HW05            # chỉ định bài → HW05/commit_log.txt
#       ... -Out <file>   ghi ra file khác (vd file tạm để so)  ·  -Rev <rev>   dừng ở rev (vd tag hw05-submitted)
# Giữ tiếng Việt: Windows PowerShell 5.1 đọc stdout của git bằng [Console]::OutputEncoding (mặc định OEM) → đặt UTF-8
# trước khi gọi git; ghi file bằng .NET UTF8Encoding($false), không qua Out-File (5.1 ghi UTF-8 có BOM / UTF-16).
# Ghi chú tay (commit gõ nhầm tiền tố…) đặt ở đầu file cũ trước dòng commit đầu tiên được giữ lại khi ghi đè.
if (-not $Hw) {
    $line = Get-Content -Encoding UTF8 "tools/hw.toml" | Where-Object { $_ -match '^\s*hw\s*=\s*"([^"]+)"' } | Select-Object -First 1
    if (-not $line) { Write-Error "Không đọc được khoá hw trong tools/hw.toml; truyền tên bài làm tham số."; exit 1 }
    $Hw = [regex]::Match($line, '"([^"]+)"').Groups[1].Value
}
if (-not (Test-Path $Hw)) { Write-Error "Không có thư mục $Hw"; exit 1 }
if (-not $Out) { $Out = "$Hw/commit_log.txt" }
$utf8 = New-Object System.Text.UTF8Encoding($false)
$prevEnc = [Console]::OutputEncoding
[Console]::OutputEncoding = $utf8
try {
    $lines = & git -c i18n.logOutputEncoding=utf-8 -c core.quotepath=false log --reverse --name-status `
        --date=format:"%H:%M %d/%m/%Y" --pretty=format:"%h | %ad | %an | %s" $Rev -- $Hw
} finally { [Console]::OutputEncoding = $prevEnc }
if ($LASTEXITCODE -ne 0) { Write-Error "git log lỗi"; exit 1 }
$body = ($lines -join "`n") + "`n"
# Giữ khối ghi chú đầu file cũ (nếu có): phần trước dòng commit đầu tiên.
$note = ""
$abs = if ([IO.Path]::IsPathRooted($Out)) { $Out } else { Join-Path (Get-Location) $Out }
if (Test-Path $abs) {
    $old = [IO.File]::ReadAllText($abs, $utf8)
    $first = ($lines | Select-Object -First 1)
    $i = if ($first) { $old.IndexOf($first.Substring(0, [Math]::Min(9, $first.Length))) } else { -1 }
    if ($i -gt 0) { $note = $old.Substring(0, $i) }
}
[IO.File]::WriteAllText($abs, $note + $body, $utf8)
Write-Host "Đã ghi $Out ($($lines.Count) dòng git log$(if ($note) { ', giữ ghi chú đầu file' })). Nhớ commit file này rồi mới zip."
