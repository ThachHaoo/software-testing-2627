/*
   Licensed to the Apache Software Foundation (ASF) under one or more
   contributor license agreements.  See the NOTICE file distributed with
   this work for additional information regarding copyright ownership.
   The ASF licenses this file to You under the Apache License, Version 2.0
   (the "License"); you may not use this file except in compliance with
   the License.  You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License.
*/
var showControllersOnly = false;
var seriesFilter = "";
var filtersOnlySampleSeries = true;

/*
 * Add header in statistics table to group metrics by category
 * format
 *
 */
function summaryTableHeader(header) {
    var newRow = header.insertRow(-1);
    newRow.className = "tablesorter-no-sort";
    var cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Requests";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 3;
    cell.innerHTML = "Executions";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 7;
    cell.innerHTML = "Response Times (ms)";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 1;
    cell.innerHTML = "Throughput";
    newRow.appendChild(cell);

    cell = document.createElement('th');
    cell.setAttribute("data-sorter", false);
    cell.colSpan = 2;
    cell.innerHTML = "Network (KB/sec)";
    newRow.appendChild(cell);
}

/*
 * Populates the table identified by id parameter with the specified data and
 * format
 *
 */
function createTable(table, info, formatter, defaultSorts, seriesIndex, headerCreator) {
    var tableRef = table[0];

    // Create header and populate it with data.titles array
    var header = tableRef.createTHead();

    // Call callback is available
    if(headerCreator) {
        headerCreator(header);
    }

    var newRow = header.insertRow(-1);
    for (var index = 0; index < info.titles.length; index++) {
        var cell = document.createElement('th');
        cell.innerHTML = info.titles[index];
        newRow.appendChild(cell);
    }

    var tBody;

    // Create overall body if defined
    if(info.overall){
        tBody = document.createElement('tbody');
        tBody.className = "tablesorter-no-sort";
        tableRef.appendChild(tBody);
        var newRow = tBody.insertRow(-1);
        var data = info.overall.data;
        for(var index=0;index < data.length; index++){
            var cell = newRow.insertCell(-1);
            cell.innerHTML = formatter ? formatter(index, data[index]): data[index];
        }
    }

    // Create regular body
    tBody = document.createElement('tbody');
    tableRef.appendChild(tBody);

    var regexp;
    if(seriesFilter) {
        regexp = new RegExp(seriesFilter, 'i');
    }
    // Populate body with data.items array
    for(var index=0; index < info.items.length; index++){
        var item = info.items[index];
        if((!regexp || filtersOnlySampleSeries && !info.supportsControllersDiscrimination || regexp.test(item.data[seriesIndex]))
                &&
                (!showControllersOnly || !info.supportsControllersDiscrimination || item.isController)){
            if(item.data.length > 0) {
                var newRow = tBody.insertRow(-1);
                for(var col=0; col < item.data.length; col++){
                    var cell = newRow.insertCell(-1);
                    cell.innerHTML = formatter ? formatter(col, item.data[col]) : item.data[col];
                }
            }
        }
    }

    // Add support of columns sort
    table.tablesorter({sortList : defaultSorts});
}

$(document).ready(function() {

    // Customize table sorter default options
    $.extend( $.tablesorter.defaults, {
        theme: 'blue',
        cssInfoBlock: "tablesorter-no-sort",
        widthFixed: true,
        widgets: ['zebra']
    });

    var data = {"OkPercent": 100.0, "KoPercent": 0.0};
    var dataset = [
        {
            "label" : "FAIL",
            "data" : data.KoPercent,
            "color" : "#FF6347"
        },
        {
            "label" : "PASS",
            "data" : data.OkPercent,
            "color" : "#9ACD32"
        }];
    $.plot($("#flot-requests-summary"), dataset, {
        series : {
            pie : {
                show : true,
                radius : 1,
                label : {
                    show : true,
                    radius : 3 / 4,
                    formatter : function(label, series) {
                        return '<div style="font-size:8pt;text-align:center;padding:2px;color:white;">'
                            + label
                            + '<br/>'
                            + Math.round10(series.percent, -2)
                            + '%</div>';
                    },
                    background : {
                        opacity : 0.5,
                        color : '#000'
                    }
                }
            }
        },
        legend : {
            show : true
        }
    });

    // Creates APDEX table
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [1.0, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [1.0, 500, 1500, "L3_POST_login_sai_3"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_lockout"], "isController": false}, {"data": [1.0, 500, 1500, "03_POST_checkout"], "isController": false}, {"data": [1.0, 500, 1500, "L4_POST_login_dung_khi_khoa"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_user"], "isController": false}, {"data": [1.0, 500, 1500, "01_POST_login"], "isController": false}, {"data": [1.0, 500, 1500, "04_GET_my_orders"], "isController": false}, {"data": [1.0, 500, 1500, "L2_POST_login_sai_2"], "isController": false}, {"data": [1.0, 500, 1500, "02_GET_products"], "isController": false}, {"data": [1.0, 500, 1500, "L1_POST_login_sai_1"], "isController": false}]}, function(index, item){
        switch(index){
            case 0:
                item = item.toFixed(3);
                break;
            case 1:
            case 2:
                item = formatDuration(item);
                break;
        }
        return item;
    }, [[0, 0]], 3);

    // Create statistics table
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 551, 0, 0.0, 8.696914700544458, 2, 193, 6.0, 15.0, 20.0, 75.36000000000058, 7.331807536725569, 2.511056758303172, 1.8308597700327336], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["L3_POST_login_sai_3", 20, 0, 0.0, 6.150000000000001, 2, 26, 4.0, 12.800000000000004, 25.34999999999999, 26.0, 0.5127153404429861, 0.1712389125307629, 0.11593675496052092], "isController": false}, {"data": ["00_setup_register_lockout", 20, 0, 0.0, 18.849999999999998, 7, 119, 14.0, 27.00000000000002, 114.44999999999993, 119.0, 37.03703703703704, 11.458333333333332, 9.190538194444445], "isController": false}, {"data": ["03_POST_checkout", 12, 0, 0.0, 15.833333333333332, 7, 53, 11.5, 46.10000000000002, 53.0, 53.0, 0.2541995890439977, 0.07751349773338699, 0.11452221068909271], "isController": false}, {"data": ["L4_POST_login_dung_khi_khoa", 20, 0, 0.0, 4.550000000000001, 2, 10, 4.0, 9.0, 9.95, 10.0, 0.5127021969289138, 0.1712345228024302, 0.11493241143069548], "isController": false}, {"data": ["00_setup_register_user", 400, 0, 0.0, 8.302499999999998, 2, 128, 6.0, 14.900000000000034, 19.94999999999999, 59.98000000000002, 101.39416983523446, 31.46783903675539, 25.39409062103929], "isController": false}, {"data": ["01_POST_login", 14, 0, 0.0, 5.285714285714286, 3, 11, 4.5, 10.0, 11.0, 11.0, 0.24235709586954265, 0.15196344411072257, 0.054283526425579064], "isController": false}, {"data": ["04_GET_my_orders", 12, 0, 0.0, 6.583333333333333, 2, 32, 4.0, 24.50000000000003, 32.0, 32.0, 0.2519420533277346, 0.09665159825740079, 0.0803311332143607], "isController": false}, {"data": ["L2_POST_login_sai_2", 20, 0, 0.0, 16.650000000000002, 2, 193, 4.0, 33.400000000000034, 185.09999999999988, 193.0, 0.5127942156812471, 0.15724353879288241, 0.1159545904697195], "isController": false}, {"data": ["02_GET_products", 13, 0, 0.0, 3.3846153846153846, 2, 8, 3.0, 7.199999999999999, 8.0, 8.0, 0.2428816979299006, 0.29364017777071966, 0.03795026530154697], "isController": false}, {"data": ["L1_POST_login_sai_1", 20, 0, 0.0, 8.0, 2, 46, 4.5, 14.700000000000006, 44.449999999999974, 46.0, 0.5126233499935922, 0.15719114443162885, 0.11591595379982059], "isController": false}]}, function(index, item){
        switch(index){
            // Errors pct
            case 3:
                item = item.toFixed(2) + '%';
                break;
            // Mean
            case 4:
            // Mean
            case 7:
            // Median
            case 8:
            // Percentile 1
            case 9:
            // Percentile 2
            case 10:
            // Percentile 3
            case 11:
            // Throughput
            case 12:
            // Kbytes/s
            case 13:
            // Sent Kbytes/s
                item = item.toFixed(2);
                break;
        }
        return item;
    }, [[0, 0]], 0, summaryTableHeader);

    // Create error table
    createTable($("#errorsTable"), {"supportsControllersDiscrimination": false, "titles": ["Type of error", "Number of errors", "% in errors", "% in all samples"], "items": []}, function(index, item){
        switch(index){
            case 2:
            case 3:
                item = item.toFixed(2) + '%';
                break;
        }
        return item;
    }, [[1, 1]]);

        // Create top5 errors by sampler
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 551, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
