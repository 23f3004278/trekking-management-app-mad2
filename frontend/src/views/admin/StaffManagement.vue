<template>

<Navbar />

<div>

<h2>Manage Staff</h2>

<h3>Create Staff</h3>

<form @submit.prevent="addStaff">

    <input
        v-model="form.full_name"
        placeholder="Full Name"
    >

    <input
        v-model="form.email"
        type="email"
        placeholder="Email"
    >

    <input
        v-model="form.password"
        type="password"
        placeholder="Password"
    >

    <button type="submit">
        Create Staff
    </button>

</form>

<br>

<input
    v-model="keyword"
    placeholder="Search by ID or Name"
/>

<button @click="search">
    Search
</button>

<button @click="loadStaff">
    Reset
</button>

<table>

<thead>

<tr>

<th>ID</th>
<th>Name</th>
<th>Email</th>
<th>Status</th>
<th>Actions</th>

</tr>

</thead>

<tbody>

<tr
v-for="staff in staffList"
:key="staff.user_id"
>

<td>{{ staff.user_id }}</td>
<td>{{ staff.full_name }}</td>
<td>{{ staff.email }}</td>
<td>{{ staff.user_status }}</td>

<td>

<button @click="toggleStatus(staff)">

{{ staff.user_status === "active" ? "Deactivate" : "Activate" }}

</button>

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
    getAllStaff,
    createStaff,
    updateStaff,
    activateStaff,
    deactivateStaff,
    searchStaff
} from "../../api/staff";

const staffList = ref([]);

const keyword = ref("");

const form = ref({

    full_name: "",
    email: "",
    password: ""

});

async function loadStaff(){

    keyword.value = "";

    staffList.value = await getAllStaff();

}

async function search() {

    if (!keyword.value) {
        loadStaff();
        return;
    }

    staffList.value = await searchStaff(keyword.value);
}

async function addStaff(){

    await createStaff(form.value);

    form.value = {

        full_name: "",
        email: "",
        password: ""

    };

    loadStaff();

}

async function toggleStatus(staff){

if(staff.user_status==="active"){

await deactivateStaff(staff.user_id);

}

else{

await activateStaff(staff.user_id);

}

loadStaff();

}

onMounted(loadStaff);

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