<template>

<div>

    <h2>Manage Treks</h2>

    <input v-model="keyword" placeholder="Search by ID or Name">

    <button @click="search">Search</button>

    <button @click="loadTreks">Show All</button>

    <br><br>

    <form @submit.prevent="saveTrek">

        <input v-model="form.name" placeholder="Name">

        <input v-model.number="form.duration" type="number" placeholder="Duration">

        <input v-model.number="form.cost" type="number" placeholder="Cost">

        <input v-model.number="form.available_slots" type="number" placeholder="Available Slots">

        <input v-model="form.difficulty_level" placeholder="Difficulty">

        <input v-model="form.location" placeholder="Location">

        <input v-model="form.trek_status" placeholder="Status">

        <input v-model="form.start_date" type="date">

        <input v-model="form.end_date" type="date">

        <input v-model.number="form.staff_id" type="number" placeholder="Staff ID">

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
                <th>Status</th>
                <th>Slots</th>
                <th>Actions</th>

            </tr>

        </thead>

        <tbody>

            <tr
                v-for="trek in treks"
                :key="trek.trek_id"
            >

                <td>{{ trek.trek_id }}</td>

                <td>{{ trek.name }}</td>

                <td>{{ trek.location }}</td>

                <td>{{ trek.trek_status }}</td>

                <td>{{ trek.available_slots }}</td>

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

input{

    display:block;

    margin:8px 0;

    padding:8px;

    width:250px;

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