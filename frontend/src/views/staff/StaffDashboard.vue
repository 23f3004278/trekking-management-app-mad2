<template>

    <Navbar />

    <div>

        <h2>Staff Dashboard</h2>

        <h3>Assigned Treks: {{ dashboard.assigned_treks }}</h3>

        <h3>Registered Trekkers: {{ dashboard.registered_trekkers }}</h3>

        <table>

            <thead>

                <tr>

                    <th>Name</th>
                    <th>Location</th>
                    <th>Slots</th>
                    <th>Status</th>
                    <th>Registered</th>
                    <th>Actions</th>

                </tr>

            </thead>

            <tbody>

                <tr
                    v-for="trek in dashboard.treks"
                    :key="trek.trek_id"
                >

                    <td>{{ trek.name }}</td>

                    <td>{{ trek.location }}</td>

                    <td>

                        <input
                            type="number"
                            v-model.number="trek.available_slots"
                        >

                    </td>

                    <td>

                        <select v-model="trek.trek_status">

                            <option value="started">Started</option>

                            <option value="ongoing">Ongoing</option>

                            <option value="completed">Completed</option>

                        </select>

                    </td>

                    <td>{{ trek.registered_trekkers }}</td>

                    <td>

                        <button @click="saveSlots(trek)">
                            Save Slots
                        </button>

                        <button @click="saveStatus(trek)">
                            Save Status
                        </button>

                        <RouterLink
                            :to="`/staff/participants/${trek.trek_id}`"
                        >
                            Participants
                        </RouterLink>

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

    getStaffDashboard,
    updateSlots,
    updateProgress

} from "../../api/staff";

const dashboard = ref({

    assigned_treks:0,

    registered_trekkers:0,

    treks:[]

});

async function loadDashboard(){

    dashboard.value = await getStaffDashboard();

}

onMounted(loadDashboard);

async function saveSlots(trek){

    await updateSlots(

        trek.trek_id,

        trek.available_slots

    );

    alert("Slots Updated");

}

async function saveStatus(trek){

    await updateProgress(

        trek.trek_id,

        trek.trek_status

    );

    alert("Status Updated");

}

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

input,
select{

    width:100%;

}

button{

    margin-right:5px;

}

</style>