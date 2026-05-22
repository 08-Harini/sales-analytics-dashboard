const fmt = new Intl.NumberFormat('en-IN', { maximumFractionDigits: 2 });
const money = (v) => '₹ ' + fmt.format(v || 0);

async function loadData(){
  const response = await fetch('static/js/dashboard-data.json');
  if(!response.ok){ throw new Error('dashboard-data.json not found. Check static/js folder.'); }
  return await response.json();
}

function setText(id, value){ document.getElementById(id).textContent = value; }
function labels(data, key){ return data.map(x => x[key]); }
function values(data, key){ return data.map(x => x[key]); }

function createBar(id, title, labelData, valueData){
  new Chart(document.getElementById(id), {
    type: 'bar',
    data: { labels: labelData, datasets: [{ label: title, data: valueData }] },
    options: { responsive: true, maintainAspectRatio: false, plugins: { legend: { display: false } }, scales: { y: { beginAtZero: true } } }
  });
}
function createLine(id, title, labelData, valueData){
  new Chart(document.getElementById(id), {
    type: 'line',
    data: { labels: labelData, datasets: [{ label: title, data: valueData, tension: .35, fill: false }] },
    options: { responsive: true, maintainAspectRatio: false }
  });
}
function createDoughnut(id, labelData, valueData){
  new Chart(document.getElementById(id), {
    type: 'doughnut',
    data: { labels: labelData, datasets: [{ data: valueData }] },
    options: { responsive: true, maintainAspectRatio: false }
  });
}

function fillTable(rows){
  const body = document.getElementById('ordersBody');
  body.innerHTML = rows.map(r => `
    <tr>
      <td>${r.Salesperson}</td><td>${r.Product}</td><td>${r.Region}</td><td>${r.Customer}</td>
      <td>${r.Date}</td><td>${fmt.format(r.No_Items)}</td><td>${money(r.revenue)}</td><td>${money(r.Profit)}</td><td>${fmt.format(r.Profit_Margin)}%</td>
    </tr>`).join('');
}

loadData().then(data => {
  const k = data.kpis;
  setText('totalRevenue', money(k.total_revenue));
  setText('totalProfit', money(k.total_profit));
  setText('totalOrders', fmt.format(k.total_orders));
  setText('totalUnits', fmt.format(k.total_units));
  setText('avgOrder', money(k.avg_order_value));
  setText('profitMargin', fmt.format(k.profit_margin) + '%');
  setText('topProduct', k.top_product);
  setText('topRegion', k.top_region);

  createBar('productChart', 'Revenue', labels(data.product, 'Product'), values(data.product, 'revenue'));
  createDoughnut('regionChart', labels(data.region, 'Region'), values(data.region, 'revenue'));
  createBar('customerChart', 'Revenue', labels(data.customer, 'Customer'), values(data.customer, 'revenue'));
  createBar('salespersonChart', 'Revenue', labels(data.salesperson, 'Salesperson'), values(data.salesperson, 'revenue'));
  createLine('yearChart', 'Revenue', labels(data.yearly, 'Year'), values(data.yearly, 'revenue'));
  createLine('profitChart', 'Profit', labels(data.yearly, 'Year'), values(data.yearly, 'profit'));
  fillTable(data.top_orders);
}).catch(err => {
  console.error(err);
  document.body.insertAdjacentHTML('afterbegin', `<div class="alert alert-danger m-3">${err.message}</div>`);
});