<template>

<Navbar />

<div>

<h2>Bookings</h2>

<input
    v-model="keyword"
    placeholder="Search Booking/User/Trek"
/>

<button @click="search">
    Search
</button>

<button @click="loadBookings">
    Reset
</button>

<table>

<thead>

<tr>

<th>ID</th>
<th>User</th>
<th>Trek</th>
<th>Status</th>
<th>Payment</th>

</tr>

</thead>

<tbody>

<tr
v-for="booking in bookings"
:key="booking.booking_id"
>

<td>{{ booking.booking_id }}</td>
<td>{{ booking.trekker_name || booking.full_name }}</td>
<td>{{ booking.trek_name }}</td>
<td>{{ booking.booking_status }}</td>
<td>{{ booking.payment_status }}</td>

</tr>

</tbody>

</table>

</div>

</template>

<script setup>

import { ref, onMounted } from "vue";

import Navbar from "../../components/Navbar.vue";

import {
    getAllBookings,
    searchBookings
} from "../../api/booking";

const bookings = ref([]);

const keyword = ref("");

async function loadBookings(){

    bookings.value = await getAllBookings();

}

async function search(){

    if(!keyword.value){

        loadBookings();

        return;

    }

    bookings.value = await searchBookings(keyword.value);

}

onMounted(loadBookings);

</script>

<style scoped>

table{

width:100%;
border-collapse:collapse;
margin-top:20px;

}

th,
td{

border:1px solid #ccc;
padding:10px;

}

</style>