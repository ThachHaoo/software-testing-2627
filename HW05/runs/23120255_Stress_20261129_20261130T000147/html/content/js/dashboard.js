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
    createTable($("#apdexTable"), {"supportsControllersDiscrimination": true, "overall": {"data": [0.9975165480515602, 500, 1500, "Total"], "isController": false}, "titles": ["Apdex", "T (Toleration threshold)", "F (Frustration threshold)", "Label"], "items": [{"data": [1.0, 500, 1500, "L3_POST_login_sai_3"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_lockout"], "isController": false}, {"data": [0.9977026649087058, 500, 1500, "03_POST_checkout"], "isController": false}, {"data": [1.0, 500, 1500, "L4_POST_login_dung_khi_khoa"], "isController": false}, {"data": [1.0, 500, 1500, "00_setup_register_user"], "isController": false}, {"data": [0.9975111004918066, 500, 1500, "01_POST_login"], "isController": false}, {"data": [0.9967007918099656, 500, 1500, "04_GET_my_orders"], "isController": false}, {"data": [1.0, 500, 1500, "L2_POST_login_sai_2"], "isController": false}, {"data": [0.9981251371242795, 500, 1500, "02_GET_products"], "isController": false}, {"data": [1.0, 500, 1500, "L1_POST_login_sai_1"], "isController": false}]}, function(index, item){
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
    createTable($("#statisticsTable"), {"supportsControllersDiscrimination": true, "overall": {"data": ["Total", 200930, 0, 0.0, 43.02670581794594, 0, 969, 186.0, 412.90000000000146, 480.0, 685.0, 278.0887952069023, 713.6249306265821, 80.15955442803087], "isController": false}, "titles": ["Label", "#Samples", "FAIL", "Error %", "Average", "Min", "Max", "Median", "90th pct", "95th pct", "99th pct", "Transactions/s", "Received", "Sent"], "items": [{"data": ["L3_POST_login_sai_3", 20, 0, 0.0, 2.8999999999999995, 1, 6, 3.0, 4.900000000000002, 5.949999999999999, 6.0, 0.5220160258919948, 0.17434519614752172, 0.11803985429227677], "isController": false}, {"data": ["00_setup_register_lockout", 20, 0, 0.0, 8.450000000000001, 5, 51, 6.0, 8.900000000000002, 48.89999999999997, 51.0, 86.20689655172414, 26.670258620689655, 21.391769935344826], "isController": false}, {"data": ["03_POST_checkout", 50058, 0, 0.0, 46.22973350912932, 2, 946, 48.0, 265.0, 352.0, 490.9900000000016, 69.67421895225607, 21.485932698049155, 31.505919187342894], "isController": false}, {"data": ["L4_POST_login_dung_khi_khoa", 20, 0, 0.0, 2.9000000000000004, 1, 7, 3.0, 3.900000000000002, 6.849999999999998, 7.0, 0.5220160258919948, 0.17434519614752172, 0.11702029174170646], "isController": false}, {"data": ["00_setup_register_user", 400, 0, 0.0, 4.724999999999996, 2, 51, 4.0, 7.0, 8.0, 11.990000000000009, 177.4622892635315, 55.07569875776397, 44.44529170363798], "isController": false}, {"data": ["01_POST_login", 50223, 0, 0.0, 42.6155745375626, 0, 969, 45.0, 253.0, 346.9500000000007, 501.0, 69.78227341568132, 44.09429828941518, 15.723435101030276], "isController": false}, {"data": ["04_GET_my_orders", 50012, 0, 0.0, 46.13472766536024, 1, 922, 49.0, 278.0, 372.0, 567.9800000000032, 69.65401403330891, 567.7935746489236, 22.296904933158636], "isController": false}, {"data": ["L2_POST_login_sai_2", 20, 0, 0.0, 3.0500000000000003, 1, 6, 3.0, 4.900000000000002, 5.949999999999999, 6.0, 0.5219615314351332, 0.1600546102252264, 0.11802753183965342], "isController": false}, {"data": ["02_GET_products", 50137, 0, 0.0, 37.52352554002036, 0, 948, 41.0, 209.0, 307.0, 466.0, 69.70878780926958, 84.27683526159738, 10.891998095198371], "isController": false}, {"data": ["L1_POST_login_sai_1", 20, 0, 0.0, 3.1499999999999995, 1, 9, 2.0, 8.600000000000009, 9.0, 9.0, 0.521907048354688, 0.16003790349938676, 0.11801521195950002], "isController": false}]}, function(index, item){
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
    createTable($("#top5ErrorsBySamplerTable"), {"supportsControllersDiscrimination": false, "overall": {"data": ["Total", 200930, 0, "", "", "", "", "", "", "", "", "", ""], "isController": false}, "titles": ["Sample", "#Samples", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors", "Error", "#Errors"], "items": [{"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}, {"data": [], "isController": false}]}, function(index, item){
        return item;
    }, [[0, 0]], 0);

});
