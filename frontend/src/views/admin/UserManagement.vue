<template>

    <Navbar />

    <div>

        <h2>Manage Users</h2>

        <input v-model="keyword" placeholder="Search by ID or Name"/>

        <button @click="search">Search</button>

        <button @click="loadUsers">Reset</button>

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
                    v-for="user in users"
                    :key="user.user_id"
                >

                    <td>{{ user.user_id }}</td>

                    <td>{{ user.full_name }}</td>

                    <td>{{ user.email }}</td>

                    <td>{{ user.user_status }}</td>

                    <td>

                        <button @click="toggleStatus(user)">

                            {{ user.user_status === "active" ? "Deactivate" : "Activate" }}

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
    getAllUsers,
    activateUser,
    deactivateUser,
    searchUsers
} from "../../api/user";

const users = ref([]);

const keyword = ref("");

async function loadUsers(){

    users.value = await getAllUsers();

}

async function search() {

    if (!keyword.value) {
        loadUsers();
        return;
    }

    userList.value = await searchUsers(keyword.value);
}

async function toggleStatus(user){

    if(user.user_status === "active"){

        await deactivateUser(user.user_id);

    }

    else{

        await activateUser(user.user_id);

    }

    loadUsers();

}

onMounted(loadUsers);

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

button{

    padding:5px 10px;

    cursor:pointer;

}

</style>