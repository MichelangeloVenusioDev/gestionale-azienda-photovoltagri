<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);

async function refresh() {
  rows.value = await listResource("documents");
}

async function createDocument(payload) {
  await createResource("documents", { tags: [], version: "1.0", ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Documentation & Resources" description="Template, procedure, manuali, contratti e knowledge base." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'title', label: 'Documento' },
            { key: 'category', label: 'Categoria' },
            { key: 'version', label: 'Versione' },
            { key: 'owner_name', label: 'Owner' },
            { key: 'summary', label: 'Sintesi' },
          ]"
        />
      </article>
      <article class="panel">
        <h2>Nuova risorsa</h2>
        <QuickCreateForm
          :fields="[
            { name: 'title', label: 'Titolo' },
            { name: 'url', label: 'Link' },
            { name: 'summary', label: 'Sintesi', type: 'textarea' },
            { name: 'category', label: 'Categoria', default: 'technical', options: [
              { label: 'Technical', value: 'technical' },
              { label: 'Legal', value: 'legal' },
              { label: 'Finance', value: 'finance' },
              { label: 'Training', value: 'training' },
              { label: 'Template', value: 'template' },
            ] },
          ]"
          @submit="createDocument"
        />
      </article>
    </div>
  </section>
</template>
