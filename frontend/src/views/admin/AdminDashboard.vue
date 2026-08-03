<template>

<AdminLayout>

    <h1>Admin Dashboard</h1>

    <div class="grid">

        <DashboardCard
            title="Trekkers"
            :value="dashboard.total_users"
        />

        <DashboardCard
            title="Staff"
            :value="dashboard.total_staff"
        />

        <DashboardCard
            title="Treks"
            :value="dashboard.total_treks"
        />

        <DashboardCard
            title="Bookings"
            :value="dashboard.total_bookings"
        />

    </div>

</AdminLayout>

</template>

<script setup>

import { ref, onMounted } from "vue";

import AdminLayout from "../../layouts/AdminLayout.vue";
import DashboardCard from "../../components/DashboardCard.vue";

import { getDashboard } from "../../api/admin";

const dashboard = ref({

    total_users: 0,
    total_staff: 0,
    total_treks: 0,
    total_bookings: 0

});

onMounted(async () => {

    dashboard.value = await getDashboard();

});

</script>

<style scoped>

.grid{

    margin-top:30px;

    display:grid;

    grid-template-columns:repeat(4,1fr);

    gap:20px;

}

</style>