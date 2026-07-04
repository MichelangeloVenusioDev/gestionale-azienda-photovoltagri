<script setup>
import { reactive } from "vue";

const props = defineProps({
  fields: { type: Array, required: true },
  submitLabel: { type: String, default: "Aggiungi" },
});

const emit = defineEmits(["submit"]);
const form = reactive({});

props.fields.forEach((field) => {
  form[field.name] = field.default ?? "";
});

function submit() {
  const payload = {};
  props.fields.forEach((field) => {
    const value = form[field.name];
    if (value !== "") payload[field.name] = field.type === "number" ? Number(value) : value;
  });
  emit("submit", payload);
}
</script>

<template>
  <form class="quick-form" @submit.prevent="submit">
    <label v-for="field in fields" :key="field.name">
      <span>{{ field.label }}</span>
      <select v-if="field.options" v-model="form[field.name]">
        <option v-for="option in field.options" :key="option.value" :value="option.value">
          {{ option.label }}
        </option>
      </select>
      <textarea v-else-if="field.type === 'textarea'" v-model="form[field.name]" rows="3" />
      <input v-else v-model="form[field.name]" :type="field.type || 'text'" />
    </label>
    <button class="primary-button" type="submit">{{ submitLabel }}</button>
  </form>
</template>
