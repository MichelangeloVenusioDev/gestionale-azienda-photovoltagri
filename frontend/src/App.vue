<script setup>
import { BookOpen, BriefcaseBusiness, FileText, Gauge, Lightbulb, ListChecks, Users } from "lucide-vue-next";

const navItems = [
  { to: "/", label: "Dashboard", icon: Gauge },
  { to: "/employees", label: "Dipendenti", icon: Users },
  { to: "/plants", label: "Impianti", icon: Lightbulb },
  { to: "/prospects", label: "Prospect", icon: BriefcaseBusiness },
  { to: "/patents", label: "Brevetti", icon: BookOpen },
  { to: "/documents", label: "Risorse", icon: FileText },
  { to: "/tasks", label: "Attivita", icon: ListChecks },
];
</script>

<template>
  <div class="app-shell">
    <aside class="sidebar">
      <RouterLink class="brand" to="/">
        <span class="brand-mark">SO</span>
        <span>
          <strong>SolarOps</strong>
          <small>Photovoltaic CRM</small>
        </span>
      </RouterLink>

      <nav>
        <RouterLink v-for="item in navItems" :key="item.to" :to="item.to">
          <component :is="item.icon" :size="18" />
          <span>{{ item.label }}</span>
        </RouterLink>
      </nav>
    </aside>

    <main class="main-content">
      <RouterView />
    </main>
  </div>
</template>
