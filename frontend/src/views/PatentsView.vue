<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);

async function refresh() {
  rows.value = await listResource("patents");
}

async function createPatent(payload) {
  await createResource("patents", { countries: [], ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Stato brevetti" description="Registro innovazione, deposito, esame e concessione." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'title', label: 'Titolo' },
            { key: 'code', label: 'Codice' },
            { key: 'status', label: 'Stato' },
            { key: 'filing_date', label: 'Deposito' },
            { key: 'owner_name', label: 'Owner' },
          ]"
        />
      </article>
      <article class="panel">
        <h2>Nuovo brevetto</h2>
        <QuickCreateForm
          :fields="[
            { name: 'title', label: 'Titolo' },
            { name: 'code', label: 'Codice' },
            { name: 'filing_date', label: 'Data deposito', type: 'date' },
            { name: 'abstract', label: 'Abstract', type: 'textarea' },
            { name: 'status', label: 'Stato', default: 'draft', options: [
              { label: 'Draft', value: 'draft' },
              { label: 'Filed', value: 'filed' },
              { label: 'Examination', value: 'examination' },
              { label: 'Granted', value: 'granted' },
            ] },
          ]"
          @submit="createPatent"
        />
      </article>
    </div>
  </section>
</template>
