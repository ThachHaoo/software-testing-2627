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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.9945859432116817, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [1.0, 500, 1500, "L3_POST_login_sai_3"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_lockout"], "isController": false}, {"data": [0.9931006819093462, 500, 1500, "03_POST_checkout"], "isController": false}, {"data": [1.0, 500, 1500, "L4_POST_login_dung_khi_khoa"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_user"], "isController": false}, {"data": [0.9944659656889873, 500, 1500, "01_POST_login"], "isController": false}, {"data": [0.9934798357884569, 500, 1500, "04_GET_my_orders"], "isController": false}, {"data": [1.0, 500, 1500, "L2_POST_login_sai_2"], "isController": false}, {"data": [0.9970569519567293, 500, 1500, "02_GET_products"], "isController": false}, {"data": [1.0, 500, 1500, "L1_POST_login_sai_1"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 50609, 0, 0.0, 40.7598450868425, 0, 825, 6.0, 115.0, 261.0, 511.90000000000146, 83.96740122311779, 91.73719457830477, 24.142015436843188], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["L3_POST_login_sai_3", 20, 0, 0.0, 3.6, 2, 10, 3.0, 8.600000000000009, 9.95, 10.0, 0.5214308061320263, 0.17414974189175095, 0.11790752261706121], "isController": false}, {"data": ["00_setup_register_lockout", 20, 0, 0.0, 10.45, 4, 60, 7.0, 27.300000000000036, 58.449999999999974, 60.0, 75.47169811320754, 23.349056603773583, 18.727889150943394], "isController": false}, {"data": ["03_POST_checkout", 12465, 0, 0.0, 49.1119133574008, 2, 818, 9.0, 146.0, 300.0, 543.0, 20.93100576295321, 6.440965648340632, 9.464836574119941], "isController": false}, {"data": ["L4_POST_login_dung_khi_khoa", 20, 0, 0.0, 3.3000000000000003, 1, 8, 3.0, 4.900000000000002, 7.849999999999998, 8.0, 0.521498787515319, 0.17417244661156164, 0.11690434245521629], "isController": false}, {"data": ["00_setup_register_user", 400, 0, 0.0, 5.657499999999996, 3, 60, 5.0, 7.0, 8.0, 13.0, 150.65913370998115, 46.75729755178908, 37.732462335216574], "isController": false}, {"data": ["01_POST_login", 12649, 0, 0.0, 38.787809312989175, 0, 816, 4.0, 107.0, 249.0, 512.0, 21.13114877337766, 13.352269167801268, 4.761251803702837], "isController": false}, {"data": ["04_GET_my_orders", 12423, 0, 0.0, 43.60379940433073, 0, 825, 4.0, 130.0, 299.0, 531.7600000000002, 20.88773284954544, 47.26069186937055, 6.686359081363461], "isController": false}, {"data": ["L2_POST_login_sai_2", 20, 0, 0.0, 3.7500000000000004, 2, 9, 3.5, 4.900000000000002, 8.799999999999997, 9.0, 0.5213492518638235, 0.15986686043480527, 0.11788908131744956], "isController": false}, {"data": ["02_GET_products", 12572, 0, 0.0, 33.0548838689151, 0, 816, 3.0, 92.0, 190.34999999999854, 437.8100000000013, 21.04836670902458, 25.447146470480885, 3.28880729828509], "isController": false}, {"data": ["L1_POST_login_sai_1", 20, 0, 0.0, 3.35, 2, 7, 3.0, 5.900000000000002, 6.949999999999999, 7.0, 0.521294896522963, 0.1598501928791117, 0.11787679032216025], "isController": false}]}, function(index, item){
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
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 50609, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
