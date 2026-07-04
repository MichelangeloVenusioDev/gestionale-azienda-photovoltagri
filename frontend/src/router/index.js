import { createRouter, createWebHistory } from "vue-router";

import DashboardView from "../views/DashboardView.vue";
import DocumentsView from "../views/DocumentsView.vue";
import EmployeesView from "../views/EmployeesView.vue";
import PatentsView from "../views/PatentsView.vue";
import PlantsView from "../views/PlantsView.vue";
import ProspectsView from "../views/ProspectsView.vue";
import TasksView from "../views/TasksView.vue";

const routes = [
  { path: "/", name: "dashboard", component: DashboardView },
  { path: "/employees", name: "employees", component: EmployeesView },
  { path: "/plants", name: "plants", component: PlantsView },
  { path: "/prospects", name: "prospects", component: ProspectsView },
  { path: "/patents", name: "patents", component: PatentsView },
  { path: "/documents", name: "documents", component: DocumentsView },
  { path: "/tasks", name: "tasks", component: TasksView },
];

export default createRouter({
  history: createWebHistory(),
  routes,
});
