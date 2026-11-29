# Hardware report – máy chạy HW05

Thu thập ngày 29/11/2026 bằng PowerShell (`Get-CimInstance Win32_ComputerSystem / Win32_OperatingSystem / Win32_Processor / Win32_PhysicalMemory / Win32_DiskDrive`, `java -version`, `node -v`, `jmeter --version`, `git log -1`). JMeter chạy **chung máy** với SUT.

| Mục | Giá trị |
|---|---|
| Hostname | `LAPTOP-NFIGFMR1` |
| Model | ASUSTeK Vivobook X1505VA_A1505VA |
| OS | Microsoft Windows 11 Home Single Language 10.0.26200 (build 26200), 64-bit |
| CPU | 13th Gen Intel Core i5-13500H – 12 nhân / 16 luồng, xung cơ bản 2,6 GHz |
| RAM | 15,6 GB khả dụng (2 × 8 GB, 3200 MHz) |
| Ổ đĩa | NVMe INTEL SSDPEKNU512GZ, 477 GB |
| Java | OpenJDK Temurin 25.0.3+9 LTS (`JAVA_HOME` đã đặt) |
| JMeter | Apache JMeter 5.6.3, `D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3` (không plugin) |
| Node.js | v24.15.0 |
| SUT | `tkob-team/eshop-sut` @ `de0f48f`; thư mục `backend/` không đổi mã (chỉ `database.sqlite` thay đổi do mỗi lần `node server.js` xoá + seed lại) |
| Backend | `http://localhost:3000`, khởi động lại bởi `run_scenario.ps1` trước mỗi lượt |

Ghi chú: working tree SUT còn `frontend-mobile/App.js` sửa và vài file chưa track từ bài trước — không thuộc backend, không ảnh hưởng lượt chạy hiệu năng.

## Bằng chứng do SV tự chụp

- [ ] `dxdiag` (tab System) – lưu `env/dxdiag.txt` hoặc ảnh `env/dxdiag.png`; kiểm hostname = `LAPTOP-NFIGFMR1`.
