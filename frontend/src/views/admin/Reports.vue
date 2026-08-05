<template>

<Navbar />

<div>

<h2>Reports</h2>

<table>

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

</table>

</div>

</template>

<script setup>

import { ref, onMounted } from "vue";

import Navbar from "../../components/Navbar.vue";

import { getReports } from "../../api/report";

const report = ref({});

async function loadReport(){

    report.value = await getReports();

}

onMounted(loadReport);

</script>

<style scoped>

table{

width:400px;
border-collapse:collapse;

}

td{

border:1px solid #ccc;
padding:10px;

}

</style>