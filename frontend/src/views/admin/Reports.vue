<template>

    <Navbar />

    <div>

        <h2>Admin Reports</h2>

        <table>

            <thead>
                <tr>
                    <th>Statistic</th>
                    <th>Count</th>
                </tr>
            </thead>

            <tbody>

                <tr>
                    <td>Total Treks</td>
                    <td>{{ report.total_treks }}</td>
                </tr>

                <tr>
                    <td>Open Treks</td>
                    <td>{{ report.open_treks }}</td>
                </tr>

                <tr>
                    <td>Closed Treks</td>
                    <td>{{ report.closed_treks }}</td>
                </tr>

                <tr>
                    <td>Total Users</td>
                    <td>{{ report.total_users }}</td>
                </tr>

                <tr>
                    <td>Active Users</td>
                    <td>{{ report.active_users }}</td>
                </tr>

                <tr>
                    <td>Inactive Users</td>
                    <td>{{ report.inactive_users }}</td>
                </tr>

                <tr>
                    <td>Total Staff</td>
                    <td>{{ report.total_staff }}</td>
                </tr>

                <tr>
                    <td>Active Staff</td>
                    <td>{{ report.active_staff }}</td>
                </tr>

                <tr>
                    <td>Inactive Staff</td>
                    <td>{{ report.inactive_staff }}</td>
                </tr>

                <tr>
                    <td>Total Bookings</td>
                    <td>{{ report.total_bookings }}</td>
                </tr>

            </tbody>

        </table>

    </div>

</template>


<script setup>

import { ref, onMounted } from "vue";

import Navbar from "../../components/Navbar.vue";

import { getReports } from "../../api/admin";

const report = ref({

    total_treks: 0,
    open_treks: 0,
    closed_treks: 0,

    total_users: 0,
    active_users: 0,
    inactive_users: 0,

    total_staff: 0,
    active_staff: 0,
    inactive_staff: 0,

    total_bookings: 0

});


async function loadReports() {

    report.value = await getReports();

}


onMounted(loadReports);

</script>


<style scoped>

table {

    width: 100%;

    border-collapse: collapse;

    margin-top: 20px;

}

th,
td {

    border: 1px solid #ccc;

    padding: 10px;

    text-align: left;

}

th {

    font-weight: bold;

}

</style>