const API_URL = "http://127.0.0.1:8001/api/optimize";

const DEFAULTS = {
  clinical_staff: 45,
  equipment_time: 56,
  operating_budget: 53,
  maintenance_time: 61,
  patient_flow: 55,
  max_open_services: 3,
};

const LABELS = {
  clinical_staff: "val-clinical",
  equipment_time: "val-equipment",
  operating_budget: "val-budget",
  maintenance_time: "val-maintenance",
  patient_flow: "val-flow",
  max_open_services: "val-maxopen",
};

let chart = null;

function bindSliders() {
  Object.entries(LABELS).forEach(([inputId, labelId]) => {
    const input = document.getElementById(inputId);
    const label = document.getElementById(labelId);
    input.addEventListener("input", () => {
      label.textContent = input.value;
    });
  });
}

async function runOptimization() {
  const payload = Object.fromEntries(
    Object.keys(DEFAULTS).map((id) => [id, Number(document.getElementById(id).value)])
  );

  const apiStatus = document.getElementById("api-status");
  const statusMsg = document.getElementById("status-msg");
  apiStatus.textContent = "Calculating...";
  statusMsg.textContent = "Solving optimal weekly plan...";

  try {
    const res = await fetch(API_URL, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify(payload),
    });
    const data = await res.json();

    if (data.status !== "Optimal") {
      apiStatus.textContent = data.status;
      statusMsg.textContent = data.message || "No feasible solution found.";
      return;
    }

    apiStatus.textContent = "Optimal Plan";
    statusMsg.textContent = "Verified against all hospital constraints.";

    document.getElementById("kpi-obj").textContent = `${data.objective} k`;
    document.getElementById("kpi-patients").textContent = data.total_patients;
    document.getElementById("kpi-open").textContent = `${data.total_open_services} / ${data.max_open_services}`;

    const tbody = document.getElementById("services-tbody");
    tbody.innerHTML = data.services
      .map(
        (s) => `
        <tr>
          <td><strong>${s.service}</strong></td>
          <td><span class="pill ${s.status === "OPEN" ? "open" : "closed"}">${s.status}</span></td>
          <td class="num">${s.blocks}</td>
          <td class="num">${s.patients}</td>
          <td class="num">${s.value}</td>
          <td class="num">${s.opening_charge}</td>
        </tr>`
      )
      .join("");

    renderChart(data.resources);
  } catch (err) {
    apiStatus.textContent = "Offline";
    statusMsg.textContent = "Could not connect to server. Make sure uvicorn app:app is running.";
    console.error(err);
  }
}

function renderChart(resources) {
  const ctx = document.getElementById("utilChart").getContext("2d");
  if (chart) chart.destroy();

  chart = new Chart(ctx, {
    type: "bar",
    data: {
      labels: resources.map((r) => r.name),
      datasets: [
        {
          label: "Utilization (%)",
          data: resources.map((r) => r.utilization),
          backgroundColor: resources.map((r) =>
            r.utilization >= 99 ? "#ef4444" : "#38bdf8"
          ),
          borderRadius: 6,
          maxBarThickness: 56,
        },
      ],
    },
    options: {
      responsive: true,
      maintainAspectRatio: false,
      plugins: { legend: { display: false } },
      scales: {
        y: { beginAtZero: true, max: 110, ticks: { callback: (v) => v + "%" } },
        x: { grid: { display: false } },
      },
    },
  });
}

document.getElementById("run-btn").addEventListener("click", runOptimization);
document.getElementById("reset-btn").addEventListener("click", () => {
  Object.entries(DEFAULTS).forEach(([id, val]) => {
    const el = document.getElementById(id);
    el.value = val;
    document.getElementById(LABELS[id]).textContent = val;
  });
  runOptimization();
});

bindSliders();
runOptimization();