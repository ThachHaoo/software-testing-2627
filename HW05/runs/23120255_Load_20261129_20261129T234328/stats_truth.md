# stats_truth – `23120255_Load_20261129.jtl`

14487 dòng · percentile: commons-math legacy p(n+1)

| Label | count | errors | error % | mean | min | max | p50 | p90 | p95 | p99 | req/s |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Total | 14487 | 0 | 0.00 | 4.59 | 0 | 52 | 3.00 | 9.00 | 10.00 | 13.00 | 21.854 |
| 00_setup_register_lockout | 20 | 0 | 0.00 | 8.95 | 5 | 52 | 6.00 | 9.00 | 49.85 | 52.00 | 84.388 |
| 00_setup_register_user | 400 | 0 | 0.00 | 6.12 | 2 | 52 | 6.00 | 9.00 | 10.00 | 14.97 | 138.937 |
| 01_POST_login | 3515 | 0 | 0.00 | 3.66 | 1 | 31 | 3.00 | 5.00 | 6.00 | 10.00 | 5.339 |
| 02_GET_products | 3504 | 0 | 0.00 | 2.71 | 0 | 28 | 2.00 | 4.00 | 5.00 | 8.00 | 5.345 |
| 03_POST_checkout | 3489 | 0 | 0.00 | 8.40 | 3 | 43 | 8.00 | 11.00 | 12.00 | 17.00 | 5.342 |
| 04_GET_my_orders | 3479 | 0 | 0.00 | 3.42 | 0 | 30 | 3.00 | 4.00 | 6.00 | 9.00 | 5.344 |
| L1_POST_login_sai_1 | 20 | 0 | 0.00 | 3.90 | 2 | 12 | 4.00 | 5.80 | 11.70 | 12.00 | 0.521 |
| L2_POST_login_sai_2 | 20 | 0 | 0.00 | 3.55 | 2 | 6 | 3.50 | 4.90 | 5.95 | 6.00 | 0.521 |
| L3_POST_login_sai_3 | 20 | 0 | 0.00 | 3.40 | 2 | 6 | 3.00 | 4.90 | 5.95 | 6.00 | 0.521 |
| L4_POST_login_dung_khi_khoa | 20 | 0 | 0.00 | 3.05 | 2 | 4 | 3.00 | 4.00 | 4.00 | 4.00 | 0.521 |

## Timeline theo phút

| Phút | count | lỗi | mean | p95 | max threads |
|---|---|---|---|---|---|
| 0 | 1076 | 0 | 5.5 | 10.0 | 49 |
| 1 | 1360 | 0 | 4.8 | 10.0 | 51 |
| 2 | 1328 | 0 | 4.9 | 10.5 | 50 |
| 3 | 1324 | 0 | 4.5 | 10.0 | 50 |
| 4 | 1326 | 0 | 4.6 | 10.0 | 50 |
| 5 | 1331 | 0 | 4.7 | 10.0 | 50 |
| 6 | 1325 | 0 | 4.3 | 9.0 | 50 |
| 7 | 1338 | 0 | 4.5 | 10.0 | 50 |
| 8 | 1349 | 0 | 4.2 | 9.0 | 50 |
| 9 | 1326 | 0 | 4.3 | 9.0 | 50 |
| 10 | 1332 | 0 | 4.3 | 9.0 | 50 |
| 11 | 72 | 0 | 4.4 | 11.0 | 48 |

## Đối chiếu `HW05/runs/23120255_Load_20261129_20261129T234328/html/statistics.json`

Lệch tương đối lớn nhất: **0.00%**

| Label | chỉ số | jtl_stats | statistics.json | chênh | % |
|---|---|---|---|---|---|
| Total | count | 14487.000 | 14487.000 | +0.000 | 0.00% |
| Total | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| Total | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| Total | mean | 4.589 | 4.589 | +0.000 | 0.00% |
| Total | min | 0.000 | 0.000 | +0.000 | 0.00% |
| Total | max | 52.000 | 52.000 | +0.000 | 0.00% |
| Total | p50 | 3.000 | 3.000 | +0.000 | 0.00% |
| Total | p90 | 9.000 | 9.000 | +0.000 | 0.00% |
| Total | p95 | 10.000 | 10.000 | +0.000 | 0.00% |
| Total | p99 | 13.000 | 13.000 | +0.000 | 0.00% |
| Total | req/s | 21.854 | 21.854 | +0.000 | 0.00% |
| 00_setup_register_lockout | count | 20.000 | 20.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | mean | 8.950 | 8.950 | -0.000 | 0.00% |
| 00_setup_register_lockout | min | 5.000 | 5.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | max | 52.000 | 52.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | p50 | 6.000 | 6.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | p90 | 9.000 | 9.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | p95 | 49.850 | 49.850 | +0.000 | 0.00% |
| 00_setup_register_lockout | p99 | 52.000 | 52.000 | +0.000 | 0.00% |
| 00_setup_register_lockout | req/s | 84.388 | 84.388 | +0.000 | 0.00% |
| 00_setup_register_user | count | 400.000 | 400.000 | +0.000 | 0.00% |
| 00_setup_register_user | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 00_setup_register_user | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 00_setup_register_user | mean | 6.125 | 6.125 | -0.000 | 0.00% |
| 00_setup_register_user | min | 2.000 | 2.000 | +0.000 | 0.00% |
| 00_setup_register_user | max | 52.000 | 52.000 | +0.000 | 0.00% |
| 00_setup_register_user | p50 | 6.000 | 6.000 | +0.000 | 0.00% |
| 00_setup_register_user | p90 | 9.000 | 9.000 | +0.000 | 0.00% |
| 00_setup_register_user | p95 | 10.000 | 10.000 | +0.000 | 0.00% |
| 00_setup_register_user | p99 | 14.970 | 14.970 | +0.000 | 0.00% |
| 00_setup_register_user | req/s | 138.937 | 138.937 | +0.000 | 0.00% |
| 01_POST_login | count | 3515.000 | 3515.000 | +0.000 | 0.00% |
| 01_POST_login | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 01_POST_login | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 01_POST_login | mean | 3.663 | 3.663 | +0.000 | 0.00% |
| 01_POST_login | min | 1.000 | 1.000 | +0.000 | 0.00% |
| 01_POST_login | max | 31.000 | 31.000 | +0.000 | 0.00% |
| 01_POST_login | p50 | 3.000 | 3.000 | +0.000 | 0.00% |
| 01_POST_login | p90 | 5.000 | 5.000 | +0.000 | 0.00% |
| 01_POST_login | p95 | 6.000 | 6.000 | +0.000 | 0.00% |
| 01_POST_login | p99 | 10.000 | 10.000 | +0.000 | 0.00% |
| 01_POST_login | req/s | 5.339 | 5.339 | +0.000 | 0.00% |
| 02_GET_products | count | 3504.000 | 3504.000 | +0.000 | 0.00% |
| 02_GET_products | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 02_GET_products | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 02_GET_products | mean | 2.713 | 2.713 | +0.000 | 0.00% |
| 02_GET_products | min | 0.000 | 0.000 | +0.000 | 0.00% |
| 02_GET_products | max | 28.000 | 28.000 | +0.000 | 0.00% |
| 02_GET_products | p50 | 2.000 | 2.000 | +0.000 | 0.00% |
| 02_GET_products | p90 | 4.000 | 4.000 | +0.000 | 0.00% |
| 02_GET_products | p95 | 5.000 | 5.000 | +0.000 | 0.00% |
| 02_GET_products | p99 | 8.000 | 8.000 | +0.000 | 0.00% |
| 02_GET_products | req/s | 5.345 | 5.345 | +0.000 | 0.00% |
| 03_POST_checkout | count | 3489.000 | 3489.000 | +0.000 | 0.00% |
| 03_POST_checkout | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 03_POST_checkout | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 03_POST_checkout | mean | 8.398 | 8.398 | -0.000 | 0.00% |
| 03_POST_checkout | min | 3.000 | 3.000 | +0.000 | 0.00% |
| 03_POST_checkout | max | 43.000 | 43.000 | +0.000 | 0.00% |
| 03_POST_checkout | p50 | 8.000 | 8.000 | +0.000 | 0.00% |
| 03_POST_checkout | p90 | 11.000 | 11.000 | +0.000 | 0.00% |
| 03_POST_checkout | p95 | 12.000 | 12.000 | +0.000 | 0.00% |
| 03_POST_checkout | p99 | 17.000 | 17.000 | +0.000 | 0.00% |
| 03_POST_checkout | req/s | 5.342 | 5.342 | +0.000 | 0.00% |
| 04_GET_my_orders | count | 3479.000 | 3479.000 | +0.000 | 0.00% |
| 04_GET_my_orders | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| 04_GET_my_orders | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| 04_GET_my_orders | mean | 3.416 | 3.416 | +0.000 | 0.00% |
| 04_GET_my_orders | min | 0.000 | 0.000 | +0.000 | 0.00% |
| 04_GET_my_orders | max | 30.000 | 30.000 | +0.000 | 0.00% |
| 04_GET_my_orders | p50 | 3.000 | 3.000 | +0.000 | 0.00% |
| 04_GET_my_orders | p90 | 4.000 | 4.000 | +0.000 | 0.00% |
| 04_GET_my_orders | p95 | 6.000 | 6.000 | +0.000 | 0.00% |
| 04_GET_my_orders | p99 | 9.000 | 9.000 | +0.000 | 0.00% |
| 04_GET_my_orders | req/s | 5.344 | 5.344 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | count | 20.000 | 20.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | mean | 3.900 | 3.900 | -0.000 | 0.00% |
| L1_POST_login_sai_1 | min | 2.000 | 2.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | max | 12.000 | 12.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | p50 | 4.000 | 4.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | p90 | 5.800 | 5.800 | -0.000 | 0.00% |
| L1_POST_login_sai_1 | p95 | 11.700 | 11.700 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | p99 | 12.000 | 12.000 | +0.000 | 0.00% |
| L1_POST_login_sai_1 | req/s | 0.521 | 0.521 | -0.000 | 0.00% |
| L2_POST_login_sai_2 | count | 20.000 | 20.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | mean | 3.550 | 3.550 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | min | 2.000 | 2.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | max | 6.000 | 6.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | p50 | 3.500 | 3.500 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | p90 | 4.900 | 4.900 | -0.000 | 0.00% |
| L2_POST_login_sai_2 | p95 | 5.950 | 5.950 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | p99 | 6.000 | 6.000 | +0.000 | 0.00% |
| L2_POST_login_sai_2 | req/s | 0.521 | 0.521 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | count | 20.000 | 20.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | mean | 3.400 | 3.400 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | min | 2.000 | 2.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | max | 6.000 | 6.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | p50 | 3.000 | 3.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | p90 | 4.900 | 4.900 | -0.000 | 0.00% |
| L3_POST_login_sai_3 | p95 | 5.950 | 5.950 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | p99 | 6.000 | 6.000 | +0.000 | 0.00% |
| L3_POST_login_sai_3 | req/s | 0.521 | 0.521 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | count | 20.000 | 20.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | errors | 0.000 | 0.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | error % | 0.000 | 0.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | mean | 3.050 | 3.050 | -0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | min | 2.000 | 2.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | max | 4.000 | 4.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | p50 | 3.000 | 3.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | p90 | 4.000 | 4.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | p95 | 4.000 | 4.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | p99 | 4.000 | 4.000 | +0.000 | 0.00% |
| L4_POST_login_dung_khi_khoa | req/s | 0.521 | 0.521 | +0.000 | 0.00% |
