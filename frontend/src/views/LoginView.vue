<template>
  <div class="login-container">

    <div class="login-card">

      <h2>Login</h2>

      <form @submit.prevent="login">

        <input
          v-model="email"
          type="email"
          placeholder="Email"
          required
        />

        <input
          v-model="password"
          type="password"
          placeholder="Password"
          required
        />

        <button type="submit">
          Login
        </button>

      </form>
      <p>
        Don't have an account?

        <router-link to="/register">
          Register
        </router-link>
      </p>

      <p v-if="error" class="error">
        {{ error }}
      </p>

    </div>

  </div>
</template>

<script setup>
import { ref } from "vue";
import { useRouter } from "vue-router";
import { useAuthStore } from "../stores/auth";

const email = ref("");
const password = ref("");
const error = ref("");

const router = useRouter();
const auth = useAuthStore();

async function login() {

    error.value = "";

    try {

        const response = await auth.login({
            email: email.value,
            password: password.value
        });

        if(response.role === "admin"){
            router.push("/admin-dashboard");
        }

        else if(response.role === "trek staff"){
            router.push("/staff-dashboard");
        }

        else{
            router.push("/trekker-dashboard");
        }

    }
    
    catch(err){

        error.value =
            err.response?.data?.message ||
            "Login failed";

    }

}
</script>

<style scoped>

.login-container{

    height:100vh;

    display:flex;

    justify-content:center;

    align-items:center;

    background:#f5f5f5;

}

.login-card{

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

.error{

    color:red;

    margin-top:10px;

}

</style>

