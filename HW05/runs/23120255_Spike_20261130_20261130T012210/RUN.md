# RUN – 23120255_Spike_20261130

| Mục | Giá trị |
|---|---|
| Lượt chính thức | CÓ (-Official) – số liệu dùng trong report |
| Ghi chú |  |
| Hostname | LAPTOP-NFIGFMR1 |
| CPU / luồng logic | 13th Gen Intel(R) Core(TM) i5-13500H / 16 |
| Bắt đầu JMeter (ISO) | 2026-11-30T01:22:13.7624692+07:00 |
| Kết thúc JMeter (ISO) | 2026-11-30T01:32:34.1181684+07:00 |
| Restart backend lúc | 2026-11-30T01:22:12.6462758+07:00 |
| PID backend (node) / JMeter (java) | 15480 / 11440 |
| Test plan | `D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Spike_20261130.jmx` |
| sha256 test plan | `562fc9308dd9a313644e1690a769c9f2da1e12609653ebdad7c23730f6afccec` |
| Commit repo / SUT | `c32a12e` / `de0f48f` |
| JMeter / Java | D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3 / openjdk version "25.0.3" 2026-04-21 LTS |
| Heap JMeter | `-Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m` |
| RAM trống lúc bắt đầu / tổng | 6695 MB / 16017 MB |
| Điều kiện RAM (≥ 4000 MB cho Stress/Spike) | ĐẠT – 6627 MB ≥ 4000 MB trước khi chạy; sau lượt: xem cột `avail_mb` trong `monitor.csv` |
| Exit code JMeter | 0 |
| jtl | `23120255_Spike_20261130.jtl` – 50609 dòng, 7259513 byte |
| HTML report | `html/index.html` (số liệu: `html/statistics.json`) |
| Giám sát tài nguyên | `monitor.csv` (mỗi 1 s, theo PID; cpu_pct_machine = % của cả máy, 16 luồng logic) |

Lệnh JMeter:

```
java -Dstdout.encoding=UTF-8 -Dstderr.encoding=UTF-8 -Xms1g -Xmx1g -XX:MaxMetaspaceSize=256m -jar D:\apache-jmeter-5.6.3\apache-jmeter-5.6.3\bin\ApacheJMeter.jar -n -t D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\testplans\23120255_Spike_20261130.jmx -l D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Spike_20261130_20261130T012210\23120255_Spike_20261130.jtl -e -o D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Spike_20261130_20261130T012210\html -j D:\HK7\Testing\Exercise\HW\software-testing-2627\HW05\runs\23120255_Spike_20261130_20261130T012210\jmeter.log -Jjmeter.save.saveservice.output_format=csv -Jjmeter.reportgenerator.statistic_window=-1
```

Các bước reset trước lượt: dừng tiến trình nghe cổng 3000 → `node server.js` (CSDL DROP + seed lại, mất user đăng ký thêm và trạng thái khoá) → chờ `GET /api/products` = 200.
