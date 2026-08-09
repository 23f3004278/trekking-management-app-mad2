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

        <div class="report-section">

            <h3>Monthly Report</h3>

            <button @click="createMonthlyReport">
                Generate Monthly Report
            </button>

        </div>

    </div>

</template>

<script setup>

import { ref, onMounted } from "vue";
import { getDashboard } from "../../api/admin";
import DashboardCard from "../../components/DashboardCard.vue";
import Navbar from "../../components/Navbar.vue";
import { generateMonthlyReport } from "../../api/report";

const dashboard = ref({
    total_users: 0,
    total_staff: 0,
    total_treks: 0,
    total_bookings: 0
});

async function createMonthlyReport() {

    try {

        const response = await generateMonthlyReport();

        alert(
            "Monthly report generation started successfully!"
        );

        console.log(
            "Celery task ID:",
            response.task_id
        );

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to generate monthly report"
        );

    }

}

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