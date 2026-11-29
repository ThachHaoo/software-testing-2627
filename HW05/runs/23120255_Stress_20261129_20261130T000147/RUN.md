# RUN – 23120255_Stress_20261129

| Mục | Giá trị |
|---|---|
| Lượt chính thức | CÓ (-Official) – số liệu dùng trong report |
| Ghi chú |  |
| Hostname | LAPTOP-NFIGFMR1 |
| CPU / luồng logic | 13th Gen Intel(R) Core(TM) i5-13500H / 16 |
| Bắt đầu JMeter (ISO) | 2026-11-30T00:01:50.2452135+07:00 |
| Kết thúc JMeter (ISO) | 2026-11-30T00:14:15.6566362+07:00 |
| Restart backend lúc | 2026-11-30T00:01:49.1792976+07:00 |
| PID backend (node) / JMeter (java) | 12792 / 11604 |
| Test plan | `D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Stress_20261129.jmx` |
| sha256 test plan | `7998a524afb7df768b9bfa9da97c31a46a128285ebb63476c9bc7adc50326e1d` |
| Commit repo / SUT | `1c2ead2` / `de0f48f` |
| JMeter / Java | D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3 / openjdk version "25.0.3" 2026-04-21 LTS |
| Heap JMeter | `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m` |
| RAM trống lúc bắt đầu / tổng | 5982 MB / 16017 MB |
| Điều kiện RAM (≥ 4000 MB cho Stress/Spike) | ĐẠT – 6098 MB ≥ 4000 MB trước khi chạy; sau lượt: xem cột `avail_mb` trong `monitor.csv` |
| Exit code JMeter | 0 |
| jtl | `23120255_Stress_20261129.jtl` – 200930 dòng, 28513313 byte |
| HTML report | `html/index.html` (số liệu: `html/statistics.json`) |
| Giám sát tài nguyên | `monitor.csv` (mỗi 1 s, theo PID; cpu_pct_machine = % của cả máy, 16 luồng logic) |

Lệnh JMeter:

```
java -Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m -jar D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\ApacheJMeter.jar -n -t D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Stress_20261129.jmx -l D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Stress_20261129_20261130T000147\23120255_Stress_20261129.jtl -e -o D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Stress_20261129_20261130T000147\html -j D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Stress_20261129_20261130T000147\jmeter.log -Jjmeter.save.saveservice.output_format=csv
```

Các bước reset trước lượt: dừng tiến trình nghe cổng 3000 → `node server.js` (CSDL DROP + seed lại, mất user đăng ký thêm và trạng thái khoá) → chờ `GET /api/products` = 200.
