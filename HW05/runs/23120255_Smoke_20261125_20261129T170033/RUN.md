# RUN – 23120255_Smoke_20261125

| Mục | Giá trị |
|---|---|
| Lượt chính thức | KHÔNG (lượt thử / smoke – export-ignore khi nộp) |
| Ghi chú | T1-5 smoke sau S2 (lockout delay 30 s, duration trần 3600) |
| Hostname | LAPTOP-NFIGFMR1 |
| CPU / luồng logic | 13th Gen Intel(R) Core(TM) i5-13500H / 16 |
| Bắt đầu JMeter (ISO) | 2026-11-29T17:00:36.8950359+07:00 |
| Kết thúc JMeter (ISO) | 2026-11-29T17:02:13.4747894+07:00 |
| Restart backend lúc | 2026-11-29T17:00:35.4757535+07:00 |
| PID backend (node) / JMeter (java) | 24916 / 16940 |
| Test plan | `D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Smoke_20261125.jmx` |
| sha256 test plan | `42387936a2f333347c1e06bbbbf48f39a85f43dfc8c479ad4f5f76c6161d1505` |
| Commit repo / SUT | `96eed11` / `de0f48f` |
| JMeter / Java | D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3 / openjdk version "25.0.3" 2026-04-21 LTS |
| Heap JMeter | `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m` |
| RAM trống lúc bắt đầu / tổng | 3123 MB / 16017 MB |
| Điều kiện RAM (≥ 4000 MB cho Stress/Spike) | không áp dụng (chỉ Stress/Spike); sau lượt: xem cột `avail_mb` trong `monitor.csv` |
| Exit code JMeter | 0 |
| jtl | `23120255_Smoke_20261125.jtl` – 551 dòng, 87942 byte |
| HTML report | `html/index.html` (số liệu: `html/statistics.json`) |
| Giám sát tài nguyên | `monitor.csv` (mỗi 1 s, theo PID; cpu_pct_machine = % của cả máy, 16 luồng logic) |

Lệnh JMeter:

```
java -Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m -jar D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\ApacheJMeter.jar -n -t D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Smoke_20261125.jmx -l D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T170033\23120255_Smoke_20261125.jtl -e -o D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T170033\html -j D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T170033\jmeter.log -Jjmeter.save.saveservice.output_format=csv
```

Các bước reset trước lượt: dừng tiến trình nghe cổng 3000 → `node server.js` (CSDL DROP + seed lại, mất user đăng ký thêm và trạng thái khoá) → chờ `GET /api/products` = 200.
