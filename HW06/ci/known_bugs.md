# TC đã biết lỗi – CI bỏ qua khi `SKIP_KNOWN_BUGS=true`

Sinh bằng `scripts/known_bugs.py` từ TC Failed của 3 lượt Newman chính thức và quyết định của SV trong `bugs/fail_groups.md`. Chỉ sửa tay cột Issue của bảng 1.

Tổng: **97 TC** – 63 TC thuộc 16 bug, 34 TC thuộc nhóm SV không lập bug. Pipeline bỏ qua 96 TC, nên "pass hết" nghĩa là pass hết trừ các TC này.

## 1. Bug và issue

| Bug | Issue | TC |
|---|---|---|
| BUG-P01 | https://github.com/tkob-team/eshop-sut/issues/319 | PRO-DOM-03, PRO-DOM-04, PRO-DOM-05, PRO-DOM-06, PRO-DOM-08, PRO-STA-04, PRO-STA-05, PRO-SEC-08 |
| BUG-P09 | https://github.com/tkob-team/eshop-sut/issues/320 | PRO-SEC-10 |
| BUG-P14 | https://github.com/tkob-team/eshop-sut/issues/321 | PRO-SV-01 |
| BUG-C01 | https://github.com/tkob-team/eshop-sut/issues/322 | CPN-DOM-01, CPN-DOM-16, CPN-DOM-17, CPN-DOM-30, CPN-DOM-31, CPN-STA-01, CPN-STA-05, CPN-STA-06, CPN-STA-09, CPN-SEC-01, CPN-SEC-02, CPN-SEC-03, CPN-SEC-04, CPN-SEC-06, CPN-SV-02, CPN-SV-05 |
| BUG-C03 | https://github.com/tkob-team/eshop-sut/issues/323 | CPN-DOM-04, CPN-DOM-06, CPN-DOM-08, CPN-STA-10, CPN-SCH-02 |
| BUG-C05 | https://github.com/tkob-team/eshop-sut/issues/324 | CPN-DOM-32, CPN-STA-06, CPN-SEC-01, CPN-SEC-02, CPN-SEC-03, CPN-SEC-04, CPN-SEC-05, CPN-SCH-09, CPN-SCH-10, CPN-SV-01 |
| BUG-O01 | https://github.com/tkob-team/eshop-sut/issues/325 | ORD-DOM-17, ORD-SEC-05, ORD-SEC-06, ORD-SEC-07, ORD-SEC-08, ORD-SEC-09, ORD-SCH-08, ORD-SV-03 |
| BUG-O03 | https://github.com/tkob-team/eshop-sut/issues/326 | ORD-STA-24 |
| BUG-O05 | https://github.com/tkob-team/eshop-sut/issues/327 | ORD-SV-02 |
| BUG-C06 | https://github.com/tkob-team/eshop-sut/issues/328 | CPN-DOM-31, CPN-STA-01, CPN-STA-03, CPN-STA-04, CPN-STA-09, CPN-SEC-06, CPN-SEC-07, CPN-SEC-11, CPN-SCH-06, CPN-SV-07 |
| BUG-P10 | https://github.com/tkob-team/eshop-sut/issues/329 | PRO-SCH-03 |
| BUG-P05-P06 | https://github.com/tkob-team/eshop-sut/issues/330 | PRO-DOM-28, PRO-DOM-29, PRO-DOM-31, PRO-SEC-10 |
| BUG-P08 | https://github.com/tkob-team/eshop-sut/issues/331 | PRO-STA-07 |
| BUG-P12-C09-O07 | https://github.com/tkob-team/eshop-sut/issues/332 | PRO-SV-04, CPN-SV-05, ORD-SV-05 |
| BUG-P11-C08-O06 | https://github.com/tkob-team/eshop-sut/issues/333 | PRO-SCH-06, CPN-SCH-08, ORD-SCH-05 |
| BUG-C11 | https://github.com/tkob-team/eshop-sut/issues/334 | CPN-DOM-19 |

## 2. Từng TC

| TC | Nhóm | Bug | CI |
|---|---|---|---|
| PRO-DOM-03 | P01 | BUG-P01 | bỏ qua |
| PRO-DOM-04 | P01 | BUG-P01 | bỏ qua |
| PRO-DOM-05 | P01 | BUG-P01 | bỏ qua |
| PRO-DOM-06 | P01 | BUG-P01 | bỏ qua |
| PRO-DOM-07 | P02 | SV không lập | bỏ qua |
| PRO-DOM-08 | P01 | BUG-P01 | bỏ qua |
| PRO-DOM-09 | P02 | SV không lập | bỏ qua |
| PRO-DOM-10 | P02 | SV không lập | bỏ qua |
| PRO-DOM-11 | P02 | SV không lập | bỏ qua |
| PRO-DOM-14 | P03 | SV không lập | bỏ qua |
| PRO-DOM-15 | P03 | SV không lập | bỏ qua |
| PRO-DOM-16 | P04 | SV không lập | bỏ qua |
| PRO-DOM-17 | P04 | SV không lập | bỏ qua |
| PRO-DOM-21 | P04 | SV không lập | bỏ qua |
| PRO-DOM-22 | P04 | SV không lập | bỏ qua |
| PRO-DOM-23 | P07 | SV không lập | bỏ qua |
| PRO-DOM-28 | P06 | BUG-P05-P06 | bỏ qua |
| PRO-DOM-29 | P06 | BUG-P05-P06 | bỏ qua |
| PRO-DOM-31 | P05 | BUG-P05-P06 | bỏ qua |
| PRO-STA-04 | P01 | BUG-P01 | bỏ qua |
| PRO-STA-05 | P01 | BUG-P01 | bỏ qua |
| PRO-STA-07 | P08 | BUG-P08 | bỏ qua |
| PRO-SEC-01 | P07 | SV không lập | bỏ qua |
| PRO-SEC-02 | P07 | SV không lập | bỏ qua |
| PRO-SEC-08 | P01 | BUG-P01 | bỏ qua |
| PRO-SEC-10 | P06, P09 | BUG-P05-P06, BUG-P09 | bỏ qua |
| PRO-SCH-03 | P10 | BUG-P10 | bỏ qua |
| PRO-SCH-05 | P04 | SV không lập | bỏ qua |
| PRO-SCH-06 | P11 | BUG-P11-C08-O06 | bỏ qua |
| PRO-SCH-08 | P07 | SV không lập | bỏ qua |
| PRO-SV-01 | P14 | BUG-P14 | bỏ qua |
| PRO-SV-03 | P04 | SV không lập | bỏ qua |
| PRO-SV-04 | P12 | BUG-P12-C09-O07 | bỏ qua |
| PRO-SV-05 | P02 | SV không lập | bỏ qua |
| PRO-SV-06 | P13 | SV không lập | bỏ qua |
| CPN-DOM-01 | C01 | BUG-C01 | bỏ qua |
| CPN-DOM-04 | C03 | BUG-C03 | bỏ qua |
| CPN-DOM-06 | C03 | BUG-C03 | bỏ qua |
| CPN-DOM-08 | C03 | BUG-C03 | bỏ qua |
| CPN-DOM-14 | C10 | SV không lập | bỏ qua |
| CPN-DOM-15 | C10 | SV không lập | bỏ qua |
| CPN-DOM-16 | C01 | BUG-C01 | bỏ qua |
| CPN-DOM-17 | C01 | BUG-C01 | bỏ qua |
| CPN-DOM-19 | C11 | BUG-C11 | bỏ qua |
| CPN-DOM-24 | C07 | SV không lập | bỏ qua |
| CPN-DOM-25 | C07 | SV không lập | bỏ qua |
| CPN-DOM-29 | C07 | SV không lập | bỏ qua |
| CPN-DOM-30 | C02 | BUG-C01 | bỏ qua |
| CPN-DOM-31 | C02, C06 | BUG-C01, BUG-C06 | bỏ qua |
| CPN-DOM-32 | C05 | BUG-C05 | bỏ qua |
| CPN-STA-01 | C02, C06 | BUG-C01, BUG-C06 | bỏ qua |
| CPN-STA-03 | C06 | BUG-C06 | bỏ qua |
| CPN-STA-04 | C06 | BUG-C06 | bỏ qua |
| CPN-STA-05 | C02 | BUG-C01 | bỏ qua |
| CPN-STA-06 | C02, C05 | BUG-C01, BUG-C05 | bỏ qua |
| CPN-STA-08 | C07 | SV không lập | bỏ qua |
| CPN-STA-09 | C02, C06 | BUG-C01, BUG-C06 | bỏ qua |
| CPN-STA-10 | C04 | BUG-C03 | bỏ qua |
| CPN-SEC-01 | C02, C05 | BUG-C01, BUG-C05 | bỏ qua |
| CPN-SEC-02 | C02, C05 | BUG-C01, BUG-C05 | bỏ qua |
| CPN-SEC-03 | C02, C05 | BUG-C01, BUG-C05 | bỏ qua |
| CPN-SEC-04 | C02, C05 | BUG-C01, BUG-C05 | bỏ qua |
| CPN-SEC-05 | C12 | BUG-C05 | bỏ qua |
| CPN-SEC-06 | C02, C06 | BUG-C01, BUG-C06 | bỏ qua |
| CPN-SEC-07 | C06 | BUG-C06 | bỏ qua |
| CPN-SEC-08 | C07 | SV không lập | bỏ qua |
| CPN-SEC-09 | C07 | SV không lập | bỏ qua |
| CPN-SEC-10 | C07 | SV không lập | bỏ qua |
| CPN-SEC-11 | C06 | BUG-C06 | bỏ qua |
| CPN-SCH-02 | C04 | BUG-C03 | bỏ qua |
| CPN-SCH-03 | C07 | SV không lập | bỏ qua |
| CPN-SCH-06 | C06 | BUG-C06 | bỏ qua |
| CPN-SCH-07 | C10 | SV không lập | bỏ qua |
| CPN-SCH-08 | C08 | BUG-P11-C08-O06 | bỏ qua |
| CPN-SCH-09 | C05 | BUG-C05 | bỏ qua |
| CPN-SCH-10 | C05 | BUG-C05 | bỏ qua |
| CPN-SV-01 | C12 | BUG-C05 | bỏ qua |
| CPN-SV-02 | C02 | BUG-C01 | bỏ qua |
| CPN-SV-05 | C02, C09 | BUG-C01, BUG-P12-C09-O07 | bỏ qua |
| CPN-SV-06 | C07 | SV không lập | bỏ qua |
| CPN-SV-07 | C06 | BUG-C06 | bỏ qua |
| ORD-DOM-16 | O04 | SV không lập | bỏ qua |
| ORD-DOM-17 | O01 | BUG-O01 | bỏ qua |
| ORD-STA-24 | O03 | BUG-O03 | bỏ qua |
| ORD-SEC-01 | O04 | SV không lập | bỏ qua |
| ORD-SEC-02 | O04 | SV không lập | bỏ qua |
| ORD-SEC-05 | O01 | BUG-O01 | bỏ qua |
| ORD-SEC-06 | O01 | BUG-O01 | bỏ qua |
| ORD-SEC-07 | O01 | BUG-O01 | bỏ qua |
| ORD-SEC-08 | O02 | BUG-O01 | bỏ qua |
| ORD-SEC-09 | O02 | BUG-O01 | bỏ qua |
| ORD-SCH-05 | O06 | BUG-P11-C08-O06 | bỏ qua |
| ORD-SCH-07 | O04 | SV không lập | bỏ qua |
| ORD-SCH-08 | O01 | BUG-O01 | **chạy** (cố ý, để pipeline có 1 TC fail) |
| ORD-SV-02 | O05 | BUG-O05 | bỏ qua |
| ORD-SV-03 | O02 | BUG-O01 | bỏ qua |
| ORD-SV-05 | O07 | BUG-P12-C09-O07 | bỏ qua |
