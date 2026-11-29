# RUN – 23120255_Load_20261129

| Mục | Giá trị |
|---|---|
| Lượt chính thức | CÓ (-Official) – số liệu dùng trong report |
| Ghi chú |  |
| Hostname | LAPTOP-NFIGFMR1 |
| CPU / luồng logic | 13th Gen Intel(R) Core(TM) i5-13500H / 16 |
| Bắt đầu JMeter (ISO) | 2026-11-29T23:43:32.4357174+07:00 |
| Kết thúc JMeter (ISO) | 2026-11-29T23:54:51.1849772+07:00 |
| Restart backend lúc | 2026-11-29T23:43:31.3960248+07:00 |
| PID backend (node) / JMeter (java) | 19768 / 5260 |
| Test plan | `D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Load_20261129.jmx` |
| sha256 test plan | `28470ee1abf3847420a7c2c065245c97229b8da4b8d0741665c027510a912b0e` |
| Commit repo / SUT | `ca7ae63` / `de0f48f` |
| JMeter / Java | D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3 / openjdk version "25.0.3" 2026-04-21 LTS |
| Heap JMeter | `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m` |
| RAM trống lúc bắt đầu / tổng | 6775 MB / 16017 MB |
| Điều kiện RAM (≥ 4000 MB cho Stress/Spike) | không áp dụng (chỉ Stress/Spike); sau lượt: xem cột `avail_mb` trong `monitor.csv` |
| Exit code JMeter | 0 |
| jtl | `23120255_Load_20261129.jtl` – 14487 dòng, 2200251 byte |
| HTML report | `html/index.html` (số liệu: `html/statistics.json`) |
| Giám sát tài nguyên | `monitor.csv` (mỗi 1 s, theo PID; cpu_pct_machine = % của cả máy, 16 luồng logic) |

Lệnh JMeter:

```
java -Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m -jar D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\ApacheJMeter.jar -n -t D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Load_20261129.jmx -l D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Load_20261129_20261129T234328\23120255_Load_20261129.jtl -e -o D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Load_20261129_20261129T234328\html -j D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Load_20261129_20261129T234328\jmeter.log -Jjmeter.save.saveservice.output_format=csv
```

Các bước reset trước lượt: dừng tiến trình nghe cổng 3000 → `node server.js` (CSDL DROP + seed lại, mất user đăng ký thêm và trạng thái khoá) → chờ `GET /api/products` = 200.
