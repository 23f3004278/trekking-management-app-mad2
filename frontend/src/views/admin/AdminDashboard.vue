<template>

    <Navbar />

    <div>

        <h2>Admin Dashboard</h2>

        <div class="cards">

            <DashboardCard
                title="Users"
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

    </div>

</template>

<script setup>

import { ref, onMounted } from "vue";
import { getDashboard } from "../../api/admin";
import DashboardCard from "../../components/DashboardCard.vue";
import Navbar from "../../components/Navbar.vue";

const dashboard = ref({
    total_users: 0,
    total_staff: 0,
    total_treks: 0,
    total_bookings: 0
});

async function loadDashboard() {

    const data = await getDashboard();

    console.log(data);

    dashboard.value = data;

}

onMounted(loadDashboard);

</script>

<style scoped>

.cards{
    display:flex;
    gap:20px;
    margin-top:20px;
    padding:20px;
}

</style>