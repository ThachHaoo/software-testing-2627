# RUN – 23120255_Smoke_20261125

| Mục | Giá trị |
|---|---|
| Lượt chính thức | KHÔNG (lượt thử / smoke – export-ignore khi nộp) |
| Ghi chú | T1-5 smoke sau review SV (delay lockout 30 s, JSONPath my-orders) |
| Hostname | LAPTOP-NFIGFMR1 |
| CPU / luồng logic | 13th Gen Intel(R) Core(TM) i5-13500H / 16 |
| Bắt đầu JMeter (ISO) | 2026-11-29T16:57:32.6393216+07:00 |
| Kết thúc JMeter (ISO) | 2026-11-29T16:59:13.6079302+07:00 |
| Restart backend lúc | 2026-11-29T16:57:29.7736895+07:00 |
| PID backend (node) / JMeter (java) | 2556 / 3464 |
| Test plan | `D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Smoke_20261125.jmx` |
| sha256 test plan | `8d416a0bba6395d94ad116b754c319ae84b947a1ca32006104d242707c7288cd` |
| Commit repo / SUT | `4bca95c` / `de0f48f` |
| JMeter / Java | D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3 / openjdk version "25.0.3" 2026-04-21 LTS |
| Heap JMeter | `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m` |
| RAM trống lúc bắt đầu / tổng | 2052 MB / 16017 MB |
| Điều kiện RAM (≥ 4000 MB cho Stress/Spike) | không áp dụng (chỉ Stress/Spike); sau lượt: xem cột `avail_mb` trong `monitor.csv` |
| Exit code JMeter | 0 |
| jtl | `23120255_Smoke_20261125.jtl` – 471 dòng, 75391 byte |
| HTML report | `html/index.html` (số liệu: `html/statistics.json`) |
| Giám sát tài nguyên | `monitor.csv` (mỗi 1 s, theo PID; cpu_pct_machine = % của cả máy, 16 luồng logic) |

Lệnh JMeter:

```
java -Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m -jar D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\ApacheJMeter.jar -n -t D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Smoke_20261125.jmx -l D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T165726\23120255_Smoke_20261125.jtl -e -o D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T165726\html -j D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Smoke_20261125_20261129T165726\jmeter.log -Jjmeter.save.saveservice.output_format=csv
```

Các bước reset trước lượt: dừng tiến trình nghe cổng 3000 → `node server.js` (CSDL DROP + seed lại, mất user đăng ký thêm và trạng thái khoá) → chờ `GET /api/products` = 200.
