<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);
const money = new Intl.NumberFormat("it-IT", { style: "currency", currency: "EUR", maximumFractionDigits: 0 });

async function refresh() {
  rows.value = await listResource("prospects");
}

async function createProspect(payload) {
  await createResource("prospects", { probability: 20, expected_capacity_kwp: 0, ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Prospect e grafici" description="Tracciamento opportunita commerciali e valore ponderato." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'company', label: 'Azienda' },
            { key: 'contact_name', label: 'Contatto' },
            { key: 'stage', label: 'Fase' },
            { key: 'probability', label: 'Prob.' },
            { key: 'estimated_value_eur', label: 'Valore' },
            { key: 'next_action', label: 'Prossima azione' },
          ]"
        >
          <template #probability="{ row }">{{ row.probability }}%</template>
          <template #estimated_value_eur="{ row }">{{ money.format(row.estimated_value_eur) }}</template>
        </DataTable>
      </article>
      <article class="panel">
        <h2>Nuovo prospect</h2>
        <QuickCreateForm
          :fields="[
            { name: 'company', label: 'Azienda' },
            { name: 'contact_name', label: 'Contatto' },
            { name: 'email', label: 'Email', type: 'email' },
            { name: 'location', label: 'Localita' },
            { name: 'estimated_value_eur', label: 'Valore stimato', type: 'number' },
            { name: 'stage', label: 'Fase', default: 'lead', options: [
              { label: 'Lead', value: 'lead' },
              { label: 'Qualified', value: 'qualified' },
              { label: 'Proposal', value: 'proposal' },
              { label: 'Negotiation', value: 'negotiation' },
            ] },
          ]"
          @submit="createProspect"
        />
      </article>
    </div>
  </section>
</template>
