<template>

<div class="card">

    <h3>{{ title }}</h3>

    <h1>{{ value }}</h1>

</div>

</template>

<script setup>

defineProps({

    title: String,
    value: Number

});

</script>

<style scoped>

.card{

    background:white;

    padding:25px;

    border-radius:10px;

    box-shadow:0 0 10px rgba(0,0,0,.15);

    text-align:center;

}

h1{

    margin-top:15px;

    font-size:40px;

}

</style>