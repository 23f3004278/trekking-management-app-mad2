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

<th>Booking ID</th>
<th>User ID</th>
<th>User</th>
<th>Trek ID</th>
<th>Trek</th>
<th>Booking Date</th>
<th>Booking Status</th>
<th>Payment Status</th>
<th>Trek Status</th>
<th>Payment Action</th>

</tr>

</thead>

<tbody>

<tr
v-for="booking in bookings"
:key="booking.booking_id"
>

<td>{{ booking.booking_id }}</td>
<td>{{ booking.user_id }}</td>
<td>{{ booking.trekker_name || booking.full_name }}</td>
<td>{{ booking.trek_id }}</td>
<td>{{ booking.trek_name }}</td>
<td>{{ booking.booking_date }}</td>
<td>{{ booking.booking_status }}</td>
<td>{{ booking.payment_status }}</td>
<td>{{ booking.trek_status }}</td>
<td>
    <button
        v-if="booking.payment_status === 'pending'"
        @click="markPaid(booking.booking_id)"
    >
        Mark Paid
    </button>

    <span v-else>
        Paid
    </span>
</td>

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
    searchBookings,
    markPaymentPaid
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

async function markPaid(bookingId) {

    await markPaymentPaid(bookingId);

    await loadBookings();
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