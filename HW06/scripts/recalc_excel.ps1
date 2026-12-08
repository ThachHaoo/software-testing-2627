# Tính lại công thức của file Excel HW06 bằng Excel (openpyxl không lưu giá trị công thức). Chạy sau export_excel.py; đóng file trước.
#   powershell -ExecutionPolicy Bypass -File HW06/scripts/recalc_excel.ps1
$ErrorActionPreference = 'Stop'
$file = Join-Path (Split-Path $PSScriptRoot) 'excel\23120255_HW06_TestCases.xlsx'
$tmp = Join-Path $env:TEMP 'hw06_recalc.xlsx'
Copy-Item -LiteralPath $file $tmp -Force
# Excel vừa khởi động hay từ chối lệnh COM (RPC_E_CALL_REJECTED) nên phải thử lại.
function Invoke-Retry([scriptblock]$b) { foreach ($i in 1..30) { try { return (& $b) } catch { if ($i -eq 30) { throw }; Start-Sleep 1 } } }
$x = New-Object -ComObject Excel.Application
try {
  Invoke-Retry { $x.DisplayAlerts = $false }
  $wb = Invoke-Retry { $x.Workbooks.Open($tmp) }
  Invoke-Retry { $x.CalculateFull() }
  Invoke-Retry { $wb.Save() }
  Invoke-Retry { $wb.Close($false) }
} finally { Invoke-Retry { $x.Quit() }; [void][Runtime.InteropServices.Marshal]::ReleaseComObject($x) }
Copy-Item -LiteralPath $tmp $file -Force
"OK: $file"
