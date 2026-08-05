<template>

    <Navbar />

    <div>

        <h2>Participants</h2>

        <table>

            <thead>

                <tr>

                    <th>Name</th>
                    <th>Email</th>
                    <th>Booking Status</th>
                    <th>Payment Status</th>

                </tr>

            </thead>

            <tbody>

                <tr
                    v-for="person in participants"
                    :key="person.booking_id"
                >

                    <td>{{ person.full_name }}</td>

                    <td>{{ person.email }}</td>

                    <td>{{ person.booking_status }}</td>

                    <td>{{ person.payment_status }}</td>

                </tr>

            </tbody>

        </table>

    </div>

</template>

<script setup>

import { ref, onMounted } from "vue";
import { useRoute } from "vue-router";

import Navbar from "../../components/Navbar.vue";

import { getParticipants } from "../../api/staff";

const participants = ref([]);

const route = useRoute();

async function loadParticipants(){

    participants.value = await getParticipants(route.params.id);

}

onMounted(loadParticipants);

</script>

<style scoped>

table{

    width:100%;

    margin-top:20px;

    border-collapse:collapse;

}

th,
td{

    border:1px solid #ccc;

    padding:10px;

}

</style>