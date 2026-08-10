<template>

<div>

    <h2>Manage Treks</h2>

    <input v-model="keyword" placeholder="Search by ID or Name">

    <button @click="search">Search</button>

    <button @click="loadTreks">Show All</button>

    <br><br>

    <form @submit.prevent="saveTrek">

        <label>Trek Name</label>
        <input v-model="form.name" placeholder="Enter trek name">

        <label>Duration (days)</label>
        <input v-model.number="form.duration" type="number" placeholder="Enter duration">

        <label>Cost (₹)</label>
        <input v-model.number="form.cost" type="number" placeholder="Enter trek cost">
        
        <label>Available Slots</label>
        <input v-model.number="form.available_slots" type="number" placeholder="Enter available slots">

        <label>Difficulty Level</label>
        <select v-model="form.difficulty_level">
            <option value="">Select difficulty</option>
            <option value="easy">Easy</option>
            <option value="moderate">Moderate</option>
            <option value="difficult">Difficult</option>
        </select>

        <label>Location</label>
        <input v-model="form.location" placeholder="Enter trek location">

        <label>Trek Status</label>
        <select v-model="form.trek_status">
            <option value="open">Open</option>
            <option value="closed">Closed</option>
        </select>

        <label>Start Date</label>
        <input v-model="form.start_date" type="date">

        <label>End Date</label>
        <input v-model="form.end_date" type="date">

        <label>Assigned Staff ID</label>
        <input v-model.number="form.staff_id" type="number" placeholder="Enter staff ID">

        <button type="submit">

            {{ editing ? "Update Trek" : "Create Trek" }}

        </button>

    </form>

    <br>

    <table>

        <thead>

            <tr>

                <th>ID</th>
                <th>Name</th>
                <th>Location</th>
                <th>Duration</th>
                <th>Cost</th>
                <th>Difficulty</th>
                <th>Slots</th>
                <th>Start Date</th>
                <th>End Date</th>
                <th>Staff ID</th>
                <th>Status</th>
                <th>Actions</th>

            </tr>

        </thead>

        <tbody>

            <tr
                v-for="trek in treks"
                :key="trek.trek_id"
            >

                <td>{{ trek.name }}</td>
                <td>{{ trek.location }}</td>
                <td>{{ trek.duration }}</td>
                <td>₹{{ trek.cost }}</td>
                <td>{{ trek.difficulty_level }}</td>
                <td>{{ trek.available_slots }}</td>
                <td>{{ trek.start_date }}</td>
                <td>{{ trek.end_date }}</td>
                <td>{{ trek.staff_id }}</td>
                <td>{{ trek.trek_status }}</td>

                <td>

                    <button @click="editTrek(trek)">
                        Edit
                    </button>

                    <button @click="removeTrek(trek.trek_id)">
                        Delete
                    </button>

                </td>

            </tr>

        </tbody>

    </table>

</div>

</template>

<script setup>

import { ref, onMounted } from "vue";

import {
    getAllTreks,
    createTrek,
    updateTrek,
    deleteTrek,
    searchTreks
} from "../../api/trek";

const treks = ref([]);

const keyword = ref("");

const editing = ref(false);

const currentId = ref(null);

const form = ref({
    name:"",
    duration:1,
    cost:0,
    available_slots:0,
    difficulty_level:"",
    location:"",
    trek_status:"open",
    start_date:"",
    end_date:"",
    staff_id:null
});

async function loadTreks(){

    treks.value = await getAllTreks();

}

onMounted(loadTreks);

async function search(){

    if(keyword.value===""){

        loadTreks();

        return;

    }

    treks.value = await searchTreks(keyword.value);

}

async function saveTrek(){

    if(editing.value){

        await updateTrek(currentId.value, form.value);

    }

    else{

        await createTrek(form.value);

    }

    resetForm();

    loadTreks();

}

function editTrek(trek){

    editing.value=true;

    currentId.value=trek.trek_id;

    form.value={...trek};

}

async function removeTrek(id){

    await deleteTrek(id);

    loadTreks();

}

function resetForm(){

    editing.value=false;

    currentId.value=null;

    form.value={
        name:"",
        duration:1,
        cost:0,
        available_slots:0,
        difficulty_level:"",
        location:"",
        trek_status:"open",
        start_date:"",
        end_date:"",
        staff_id:null
    };

}

</script>

<style scoped>

label{
    display:block;
    margin-top:10px;
    font-weight:bold;
}

input,
select{

    display:block;

    margin:8px 0;

    padding:8px;

    width:300px;

}

button{

    margin-right:5px;

}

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