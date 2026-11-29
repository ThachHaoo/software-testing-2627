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

    var data = {"OkPercent": 97.32973494821836, "KoPercent": 2.6702650517816395};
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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.8441924843484875, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [1.0, 500, 1500, "L3_POST_login_sai_3"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_lockout"], "isController": false}, {"data": [0.833875767838032, 500, 1500, "03_POST_checkout"], "isController": false}, {"data": [1.0, 500, 1500, "L4_POST_login_dung_khi_khoa"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_user"], "isController": false}, {"data": [0.8454968262789949, 500, 1500, "01_POST_login"], "isController": false}, {"data": [0.7706929704816006, 500, 1500, "04_GET_my_orders"], "isController": false}, {"data": [1.0, 500, 1500, "L2_POST_login_sai_2"], "isController": false}, {"data": [0.9254293417736358, 500, 1500, "02_GET_products"], "isController": false}, {"data": [1.0, 500, 1500, "L1_POST_login_sai_1"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 273456, 7302, 2.6702650517816395, 385.77885290503696, 0, 3784, 138.0, 1224.0, 1655.0, 2397.0, 377.1614414160933, 1235.6326014978372, 108.74506447601983], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["L3_POST_login_sai_3", 20, 0, 0.0, 14.200000000000001, 1, 46, 8.5, 44.10000000000002, 45.95, 46.0, 0.514456219775697, 0.17182033902664884, 0.11633040789947525], "isController": false}, {"data": ["00_setup_register_lockout", 20, 0, 0.0, 13.349999999999998, 6, 58, 10.0, 18.900000000000002, 56.04999999999997, 58.0, 57.14285714285714, 17.681361607142858, 14.179687500000002], "isController": false}, {"data": ["03_POST_checkout", 68211, 960, 1.407397633812728, 396.1634633710131, 2, 3521, 175.0, 1146.0, 1476.0, 2126.8800000000047, 94.80386270389272, 29.24080547789703, 42.86884146810754], "isController": false}, {"data": ["L4_POST_login_dung_khi_khoa", 20, 0, 0.0, 8.65, 1, 27, 7.5, 20.60000000000001, 26.699999999999996, 27.0, 0.5143371480005143, 0.1717805709142343, 0.11529891828468562], "isController": false}, {"data": ["00_setup_register_user", 400, 0, 0.0, 7.397500000000002, 3, 58, 7.0, 10.0, 11.949999999999989, 17.980000000000018, 115.97564511452595, 35.99293952957379, 29.04600971296028], "isController": false}, {"data": ["01_POST_login", 68374, 1802, 2.6355047240179017, 385.0042560037459, 0, 3758, 137.0, 1233.0, 1646.0, 2361.25, 94.8482267457184, 59.93263108927585, 21.371402412232026], "isController": false}, {"data": ["04_GET_my_orders", 68127, 3912, 5.742216742260777, 534.6870990943389, 0, 3784, 209.0, 1647.0, 2084.0, 2586.720000000001, 94.71791920051385, 1041.310000899794, 30.319609772325663], "isController": false}, {"data": ["L2_POST_login_sai_2", 20, 0, 0.0, 12.049999999999999, 1, 53, 6.0, 42.60000000000005, 52.599999999999994, 53.0, 0.5146150679291889, 0.15780188606422396, 0.11636632712793331], "isController": false}, {"data": ["02_GET_products", 68244, 628, 0.9202274192603013, 230.28944669128336, 0, 3762, 86.0, 637.0, 1095.0, 1969.550000000003, 94.70612153702469, 114.49822115511382, 14.797831490160107], "isController": false}, {"data": ["L1_POST_login_sai_1", 20, 0, 0.0, 6.500000000000001, 1, 19, 4.0, 17.800000000000004, 18.95, 19.0, 0.5144959226198133, 0.15776535127209118, 0.11633938562755641], "isController": false}]}, function(index, item){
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
    createTable($("#errorsTable"), {"supportsControllersDiscrimination": false, "titles": ["Type of error", "Number of errors", "% in errors", "% in all samples"], "items": [{"data": ["Assertion failed", 7302, 100.0, 2.6702650517816395], "isController": false}]}, function(index, item){
        switch(index){
            case 2:
            case 3:
                item = item.toFixed(2) + '%';
                break;
        }
        return item;
    }, [[1, 1]]);

        // Create top5 errors by sampler
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 273456, 7302, "Assertion failed", 7302, "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": ["03_POST_checkout", 68211, 960, "Assertion failed", 960, "", "", "", "", "", "", "", ""], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": ["01_POST_login", 68374, 1802, "Assertion failed", 1802, "", "", "", "", "", "", "", ""], "isController": false}, {"data": ["04_GET_my_orders", 68127, 3912, "Assertion failed", 3912, "", "", "", "", "", "", "", ""], "isController": false}, {"data": [], "isController": false}, {"data": ["02_GET_products", 68244, 628, "Assertion failed", 628, "", "", "", "", "", "", "", ""], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
