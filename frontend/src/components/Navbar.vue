<template>
    <nav class="navbar">

        <h2>Trekking Management System</h2>

        <button @click="logout">
            Logout
        </button>

    </nav>
</template>

<script setup>

import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const router = useRouter();
const auth = useAuthStore();

function logout(){

    auth.logout();

    router.push("/login");

}

</script>

<style scoped>

.navbar{

    display:flex;

    justify-content:space-between;

    align-items:center;

    background:#2c3e50;

    color:white;

    padding:15px 30px;

}

button{

    padding:8px 15px;

    cursor:pointer;

}

</style>