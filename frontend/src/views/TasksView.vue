<script setup>
import { onMounted, ref } from "vue";

import DataTable from "../components/DataTable.vue";
import PageHeader from "../components/PageHeader.vue";
import QuickCreateForm from "../components/QuickCreateForm.vue";
import { createResource, listResource } from "../services/api";

const rows = ref([]);

async function refresh() {
  rows.value = await listResource("tasks");
}

async function createTask(payload) {
  await createResource("tasks", { status: "todo", ...payload });
  await refresh();
}

onMounted(refresh);
</script>

<template>
  <section>
    <PageHeader title="Attivita operative" description="Task, scadenze e blocchi collegati a impianti e opportunita." />
    <div class="content-grid">
      <article class="panel">
        <DataTable
          :rows="rows"
          :columns="[
            { key: 'title', label: 'Task' },
            { key: 'status', label: 'Stato' },
            { key: 'assignee_name', label: 'Owner' },
            { key: 'plant_name', label: 'Impianto' },
            { key: 'prospect_company', label: 'Prospect' },
            { key: 'due_date', label: 'Scadenza' },
          ]"
        />
      </article>
      <article class="panel">
        <h2>Nuova attivita</h2>
        <QuickCreateForm
          :fields="[
            { name: 'title', label: 'Titolo' },
            { name: 'due_date', label: 'Scadenza', type: 'date' },
            { name: 'notes', label: 'Note', type: 'textarea' },
            { name: 'status', label: 'Stato', default: 'todo', options: [
              { label: 'To do', value: 'todo' },
              { label: 'In progress', value: 'in_progress' },
              { label: 'Blocked', value: 'blocked' },
              { label: 'Done', value: 'done' },
            ] },
          ]"
          @submit="createTask"
        />
      </article>
    </div>
  </section>
</template>
