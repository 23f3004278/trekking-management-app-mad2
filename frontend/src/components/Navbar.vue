<template>

    <nav class="navbar">

        <h2>Trekking Management System</h2>

        <div class="nav-buttons">

            <template v-if="auth.role === 'admin'">

                <button @click="goTo('/admin-dashboard')">
                    Dashboard
                </button>

                <button @click="goTo('/admin/treks')">
                    Manage Treks
                </button>

                <button @click="goTo('/admin/staff')">
                    Manage Staff
                </button>

                <button @click="goTo('/admin/users')">
                    Manage Users
                </button>

                <button @click="goTo('/admin/bookings')">
                    Bookings
                </button>

                <button @click="goTo('/admin/reports')">
                    Reports
                </button>

            </template>


            <template v-else-if="auth.role === 'trek staff'">

                <button @click="goTo('/staff-dashboard')">
                    Dashboard
                </button>

            </template>


            <!-- TREKKER NAVIGATION -->
            <template v-else-if="auth.role === 'trekker'">

                <button @click="goTo('/trekker-dashboard')">
                    Dashboard
                </button>

            </template>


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


function goTo(path) {

    router.push(path);

}


function logout() {

    auth.logout();

    router.push("/login");

}

</script>


<style scoped>

.navbar {

    display: flex;

    justify-content: space-between;

    align-items: center;

    background: #2c3e50;

    color: white;

    padding: 15px 30px;

}


.nav-buttons {

    display: flex;

    flex-wrap: wrap;

    gap: 4px;

}


button {

    padding: 9px 16px;

    cursor: pointer;

    border: 1px solid #ccc;

    background: white;

}


button:hover {

    background: #eee;

}

</style>