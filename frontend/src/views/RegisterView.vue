<template>

<div class="register-container">

    <div class="register-card">

        <h2>Register</h2>

        <form @submit.prevent="register">

            <input
                v-model="full_name"
                type="text"
                placeholder="Full Name"
                required
            >

            <input
                v-model="email"
                type="email"
                placeholder="Email"
                required
            >

            <input
                v-model="password"
                type="password"
                placeholder="Password"
                required
            >

            <button type="submit">
                Register
            </button>

        </form>

        <p>
            Already have an account?

            <router-link to="/login">
                Login
            </router-link>
        </p>

        <p class="success" v-if="success">
            {{ success }}
        </p>

        <p class="error" v-if="error">
            {{ error }}
        </p>

    </div>

</div>

</template>

<script setup>

import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const router = useRouter();

const auth = useAuthStore();

const full_name = ref("");
const email = ref("");
const password = ref("");

const success = ref("");
const error = ref("");

async function register(){

    success.value = "";
    error.value = "";

    try{

        await auth.register({

            full_name: full_name.value,
            email: email.value,
            password: password.value

        });


        success.value = "Registration successful.";

        setTimeout(() => {

            router.push("/login");

        },1500);

    }

    catch(err){

        error.value =
            err.response?.data?.message ||
            "Registration failed";

    }

}

</script>

<style scoped>

.register-container{

    height:100vh;

    display:flex;

    justify-content:center;

    align-items:center;

    background:#f5f5f5;

}

.register-card{

    width:350px;

    background:white;

    padding:30px;

    border-radius:10px;

    box-shadow:0 0 10px rgba(0,0,0,.2);

}

input{

    width:100%;

    padding:10px;

    margin-bottom:15px;

    box-sizing:border-box;

}

button{

    width:100%;

    padding:10px;

    cursor:pointer;

}

.success{

    color:green;

}

.error{

    color:red;

}


</style>


