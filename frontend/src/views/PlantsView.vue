<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);

async function refresh() {
  rows.value = await listResource("plants");
}

async function createPlant(payload) {
  await createResource("plants", { progress: 0, priority: 3, estimated_annual_mwh: 0, capex_eur: 0, ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Nuovi impianti" description="Pipeline tecnica dal feasibility study alla messa in esercizio." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'name', label: 'Impianto' },
            { key: 'client', label: 'Cliente' },
            { key: 'location', label: 'Localita' },
            { key: 'capacity_kwp', label: 'kWp' },
            { key: 'status', label: 'Stato' },
            { key: 'progress', label: 'Avanz.' },
          ]"
        >
          <template #progress="{ row }">
            <div class="progress"><span :style="{ width: `${row.progress}%` }" /></div>
          </template>
        </DataTable>
      </article>
      <article class="panel">
        <h2>Nuovo impianto</h2>
        <QuickCreateForm
          :fields="[
            { name: 'name', label: 'Nome impianto' },
            { name: 'client', label: 'Cliente' },
            { name: 'location', label: 'Localita' },
            { name: 'capacity_kwp', label: 'Potenza kWp', type: 'number' },
            { name: 'status', label: 'Stato', default: 'feasibility', options: [
              { label: 'Feasibility', value: 'feasibility' },
              { label: 'Design', value: 'design' },
              { label: 'Permitting', value: 'permitting' },
              { label: 'Installation', value: 'installation' },
              { label: 'Active', value: 'active' },
            ] },
          ]"
          @submit="createPlant"
        />
      </article>
    </div>
  </section>
</template>
