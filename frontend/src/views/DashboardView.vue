<script setup>
import { computed, onMounted, ref } from "vue";
import { Bar, Doughnut } from "vue-chartjs";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import StatCard from "../components/StatCard.vue";
import { getDashboard } from "../services/api";

const loading = ref(true);
const dashboard = ref(null);

const money = new Intl.NumberFormat("it-IT", { style: "currency", currency: "EUR", maximumFractionDigits: 0 });

const plantChart = computed(() => ({
  labels: dashboard.value?.plant_status.map((item) => item.status) || [],
  datasets: [{ data: dashboard.value?.plant_status.map((item) => item.total) || [], backgroundColor: ["#f6c453", "#2f80ed", "#27ae60", "#eb5757", "#9b51e0", "#56ccf2"] }],
}));

const prospectChart = computed(() => ({
  labels: dashboard.value?.prospect_stage.map((item) => item.stage) || [],
  datasets: [{ label: "Prospect", data: dashboard.value?.prospect_stage.map((item) => item.total) || [], backgroundColor: "#0f766e" }],
}));

onMounted(async () => {
  dashboard.value = await getDashboard();
  loading.value = false;
});
</script>

<template>
  <section>
    <PageHeader
      eyebrow="Controllo aziendale"
      title="Dashboard direzionale"
      description="Vista rapida su pipeline, cantieri, workload e priorita operative."
    />

    <div v-if="loading" class="panel">Caricamento dati...</div>
    <template v-else>
      <div class="stats-grid">
        <StatCard label="Dipendenti" :value="dashboard.totals.employees" hint="team operativo" />
        <StatCard label="Potenza gestita" :value="`${dashboard.totals.capacity_kwp} kWp`" hint="portfolio impianti" />
        <StatCard label="Pipeline" :value="money.format(dashboard.totals.pipeline_eur)" hint="opportunita aperte" />
        <StatCard label="Task aperti" :value="dashboard.totals.open_tasks" hint="da monitorare" />
      </div>

      <div class="dashboard-grid">
        <article class="panel">
          <h2>Stato impianti</h2>
          <Doughnut :data="plantChart" />
        </article>
        <article class="panel">
          <h2>Pipeline prospect</h2>
          <Bar :data="prospectChart" />
        </article>
      </div>

      <div class="dashboard-grid">
        <article class="panel">
          <h2>Impianti critici</h2>
          <DataTable
            :rows="dashboard.critical_plants"
            :columns="[
              { key: 'name', label: 'Impianto' },
              { key: 'status', label: 'Stato' },
              { key: 'progress', label: 'Avanz.' },
              { key: 'target_date', label: 'Target' },
            ]"
          >
            <template #progress="{ row }">{{ row.progress }}%</template>
          </DataTable>
        </article>
        <article class="panel">
          <h2>Prossime attivita</h2>
          <DataTable
            :rows="dashboard.upcoming_tasks"
            :columns="[
              { key: 'title', label: 'Task' },
              { key: 'assignee_name', label: 'Owner' },
              { key: 'status', label: 'Stato' },
              { key: 'due_date', label: 'Scadenza' },
            ]"
          />
        </article>
      </div>
    </template>
  </section>
</template>
