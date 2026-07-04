<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);

async function refresh() {
  rows.value = await listResource("employees");
}

async function createEmployee(payload) {
  await createResource("employees", { skills: [], workload: 40, availability: "available", ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Dipendenti" description="Ruoli, disponibilita, workload e competenze interne." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'full_name', label: 'Nome' },
            { key: 'role', label: 'Ruolo' },
            { key: 'department', label: 'Area' },
            { key: 'availability', label: 'Disponibilita' },
            { key: 'workload', label: 'Workload' },
          ]"
        >
          <template #workload="{ row }">{{ row.workload }}%</template>
        </DataTable>
      </article>
      <article class="panel">
        <h2>Nuovo dipendente</h2>
        <QuickCreateForm
          :fields="[
            { name: 'first_name', label: 'Nome' },
            { name: 'last_name', label: 'Cognome' },
            { name: 'role', label: 'Ruolo' },
            { name: 'email', label: 'Email', type: 'email' },
            { name: 'department', label: 'Area', default: 'operations', options: [
              { label: 'Operations', value: 'operations' },
              { label: 'Sales', value: 'sales' },
              { label: 'Engineering', value: 'engineering' },
              { label: 'Administration', value: 'admin' },
              { label: 'R&D', value: 'rnd' },
            ] },
          ]"
          @submit="createEmployee"
        />
      </article>
    </div>
  </section>
</template>
