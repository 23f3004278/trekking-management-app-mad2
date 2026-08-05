<template>
    <nav class="navbar">

        <h2>Trekking Management System</h2>

        <div>

            <router-link
                v-if="auth.role === 'admin'"
                to="/admin-dashboard"
            >
                Dashboard
            </router-link>

            <router-link
                v-if="auth.role === 'admin'"
                to="/admin/treks"
            >
                Manage Treks
            </router-link>

            <router-link
                v-if="auth.role === 'admin'"
                to="/admin/staff"
            >
                Manage Staff
            </router-link>

            <router-link
                v-if="auth.role === 'admin'"
                to="/admin/users"
            >
                Manage Users
            </router-link>

            <router-link
                v-if="auth.role === 'admin'"
                to="/admin/bookings"
            >
                Bookings
            </router-link>

            <router-link
                v-if="auth.role==='admin'"
                to="/admin/reports"
            >
                Reports
            </router-link>

            <button @click="logout">
                Logout
            </button>

        </div>  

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