<template>

    <div>

        <Navbar />

        <div class="container">

            <h2>User Dashboard</h2>


            <!-- DASHBOARD SUMMARY -->

            <div class="cards">

                <div class="card">

                    <h3>Total Bookings</h3>

                    <p>
                        {{ dashboard.total_bookings }}
                    </p>

                </div>


                <div class="card">

                    <h3>Upcoming Treks</h3>

                    <p>
                        {{ dashboard.upcoming_treks }}
                    </p>

                </div>


                <div class="card">

                    <h3>Completed Treks</h3>

                    <p>
                        {{ dashboard.completed_treks }}
                    </p>

                </div>

            </div>


            <!-- AVAILABLE TREKS -->

            <h3>Available Treks</h3>


            <div class="search-box">

                <input
                    v-model="search.keyword"
                    type="text"
                    placeholder="Search trek name"
                />


                <input
                    v-model="search.difficulty"
                    type="text"
                    placeholder="Difficulty"
                />


                <input
                    v-model="search.location"
                    type="text"
                    placeholder="Location"
                />


                <input
                    v-model="search.duration"
                    type="number"
                    min="1"
                    placeholder="Duration"
                />


                <button @click="searchTreksList">
                    Search
                </button>


                <button @click="loadTreks">
                    Show All
                </button>

            </div>


            <table>

                <thead>

                    <tr>

                        <th>ID</th>

                        <th>Name</th>

                        <th>Location</th>

                        <th>Duration</th>

                        <th>Difficulty</th>

                        <th>Cost</th>

                        <th>Slots</th>

                        <th>Start Date</th>

                        <th>End Date</th>

                        <th>Action</th>

                    </tr>

                </thead>


                <tbody>

                    <tr
                        v-for="trek in treks"
                        :key="trek.trek_id"
                    >

                        <td>
                            {{ trek.trek_id }}
                        </td>

                        <td>
                            {{ trek.name }}
                        </td>

                        <td>
                            {{ trek.location }}
                        </td>

                        <td>
                            {{ trek.duration }}
                        </td>

                        <td>
                            {{ trek.difficulty_level }}
                        </td>

                        <td>
                            {{ trek.cost }}
                        </td>

                        <td>
                            {{ trek.available_slots }}
                        </td>

                        <td>
                            {{ trek.start_date }}
                        </td>

                        <td>
                            {{ trek.end_date }}
                        </td>

                        <td>

                            <button
                                @click="book(trek)"
                                :disabled="trek.available_slots <= 0"
                            >
                                Book Trek
                            </button>

                        </td>

                    </tr>

                </tbody>

            </table>


            <p v-if="treks.length === 0">
                No available treks found.
            </p>


            <!-- MY BOOKINGS -->

            <h3>My Bookings</h3>


            <table>

                <thead>

                    <tr>

                        <th>Booking ID</th>

                        <th>Trek</th>

                        <th>Location</th>

                        <th>Start Date</th>

                        <th>End Date</th>

                        <th>Trek Status</th>

                        <th>Booking Status</th>

                        <th>Payment Status</th>

                        <th>Action</th>

                    </tr>

                </thead>


                <tbody>

                    <tr
                        v-for="booking in bookings"
                        :key="booking.booking_id"
                    >

                        <td>
                            {{ booking.booking_id }}
                        </td>

                        <td>
                            {{ booking.trek_name }}
                        </td>

                        <td>
                            {{ booking.location }}
                        </td>

                        <td>
                            {{ booking.start_date }}
                        </td>

                        <td>
                            {{ booking.end_date }}
                        </td>

                        <td>
                            {{ booking.trek_status }}
                        </td>

                        <td>
                            {{ booking.booking_status }}
                        </td>

                        <td>
                            {{ booking.payment_status }}
                        </td>

                        <td>

                            <button
                                v-if="
                                    booking.booking_status !==
                                    'cancelled' &&
                                    booking.trek_status !==
                                    'completed'
                                "
                                @click="cancelBooking(booking)"
                            >
                                Cancel
                            </button>

                        </td>

                    </tr>

                </tbody>

            </table>


            <p v-if="bookings.length === 0">
                No bookings found.
            </p>


            <!-- TREKKING HISTORY -->

            <h3>Trekking History</h3>


            <table>

                <thead>

                    <tr>

                        <th>Booking ID</th>

                        <th>Trek</th>

                        <th>Location</th>

                        <th>Start Date</th>

                        <th>End Date</th>

                        <th>Booking Status</th>

                        <th>Payment Status</th>

                    </tr>

                </thead>


                <tbody>

                    <tr
                        v-for="historyItem in history"
                        :key="historyItem.booking_id"
                    >

                        <td>
                            {{ historyItem.booking_id }}
                        </td>

                        <td>
                            {{ historyItem.trek_name }}
                        </td>

                        <td>
                            {{ historyItem.location }}
                        </td>

                        <td>
                            {{ historyItem.start_date }}
                        </td>

                        <td>
                            {{ historyItem.end_date }}
                        </td>

                        <td>
                            {{ historyItem.booking_status }}
                        </td>

                        <td>
                            {{ historyItem.payment_status }}
                        </td>

                    </tr>

                </tbody>

            </table>


            <p v-if="history.length === 0">
                No trekking history found.
            </p>


            <!-- PROFILE -->

            <h3>Update Profile</h3>


            <div class="profile">

                <input
                    v-model="profile.full_name"
                    type="text"
                    placeholder="Full Name"
                />


                <input
                    v-model="profile.email"
                    type="email"
                    placeholder="Email"
                />


                <input
                    v-model="profile.password"
                    type="password"
                    placeholder="New Password"
                />


                <button @click="saveProfile">
                    Update Profile
                </button>

            </div>

        </div>

    </div>

</template>


<script setup>

import { ref, onMounted } from "vue";

import Navbar from "../../components/Navbar.vue";

import {
    getUserDashboard,
    getAvailableTreks,
    searchTreks,
    bookTrek,
    getBookings,
    getTrekkingHistory,
    updateProfile,
    cancelBooking as cancelBookingApi
} from "../../api/user";


// =========================
// DASHBOARD DATA
// =========================

const dashboard = ref({

    user_id: null,

    full_name: "",

    email: "",

    total_bookings: 0,

    completed_treks: 0,

    upcoming_treks: 0

});


const treks = ref([]);

const bookings = ref([]);

const history = ref([]);


// =========================
// SEARCH
// =========================

const search = ref({

    keyword: "",

    difficulty: "",

    location: "",

    duration: ""

});


// =========================
// PROFILE
// =========================

const profile = ref({

    full_name: "",

    email: "",

    password: ""

});


// =========================
// LOAD DASHBOARD
// =========================

async function loadDashboard() {

    try {

        const data = await getUserDashboard();

        dashboard.value = data;

        profile.value.full_name =
            data.full_name;

        profile.value.email =
            data.email;

    } catch (error) {

        console.error(
            "Failed to load dashboard:",
            error
        );

    }

}


// =========================
// LOAD TREKS
// =========================

async function loadTreks() {

    try {

        treks.value =
            await getAvailableTreks();

    } catch (error) {

        console.error(
            "Failed to load treks:",
            error
        );

        alert(
            error.response?.data?.message ||
            "Failed to load treks"
        );

    }

}


// =========================
// SEARCH TREKS
// =========================

async function searchTreksList() {

    try {

        treks.value = await searchTreks(

            search.value.keyword,

            search.value.difficulty,

            search.value.location,

            search.value.duration

        );

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to search treks"
        );

    }

}


// =========================
// BOOK TREK
// =========================

async function book(trek) {

    try {

        await bookTrek(
            trek.trek_id
        );

        alert(
            "Trek booked successfully"
        );

        await loadTreks();

        await loadBookings();

        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to book trek"
        );

    }

}


// =========================
// LOAD BOOKINGS
// =========================

async function loadBookings() {

    try {

        bookings.value =
            await getBookings();

    } catch (error) {

        console.error(
            "Failed to load bookings:",
            error
        );

    }

}


// =========================
// CANCEL BOOKING
// =========================

async function cancelBooking(booking) {

    const confirmed =
        confirm(
            "Are you sure you want to cancel this booking?"
        );

    if (!confirmed) {
        return;
    }

    try {

        await cancelBookingApi(
            booking.booking_id
        );

        alert(
            "Booking cancelled successfully"
        );

        await loadBookings();

        await loadTreks();

        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to cancel booking"
        );

    }

}


// =========================
// LOAD HISTORY
// =========================

async function loadHistory() {

    try {

        history.value =
            await getTrekkingHistory();

    } catch (error) {

        console.error(
            "Failed to load history:",
            error
        );

    }

}


// =========================
// UPDATE PROFILE
// =========================

async function saveProfile() {

    try {

        const data = {

            full_name:
                profile.value.full_name,

            email:
                profile.value.email

        };


        if (profile.value.password) {

            data.password =
                profile.value.password;

        }


        await updateProfile(data);

        alert(
            "Profile updated successfully"
        );


        profile.value.password = "";


        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to update profile"
        );

    }

}


// =========================
// INITIAL LOAD
// =========================

async function loadPage() {

    await loadDashboard();

    await loadTreks();

    await loadBookings();

    await loadHistory();

}


onMounted(loadPage);

</script>


<style scoped>

.container {

    padding: 30px;

}


.cards {

    display: flex;

    gap: 20px;

    margin: 20px 0 30px 0;

}


.card {

    border: 1px solid #ccc;

    padding: 20px;

    width: 220px;

}


.card p {

    font-size: 28px;

    font-weight: bold;

}


.search-box {

    display: flex;

    gap: 10px;

    margin: 15px 0;

    flex-wrap: wrap;

}


.search-box input {

    padding: 8px;

}


table {

    width: 100%;

    border-collapse: collapse;

    margin-top: 20px;

    margin-bottom: 40px;

}


th,
td {

    border: 1px solid #ccc;

    padding: 10px;

    text-align: left;

}


button {

    margin: 3px;

    padding: 7px 10px;

    cursor: pointer;

}


button:disabled {

    cursor: not-allowed;

}


.profile {

    display: flex;

    flex-direction: column;

    gap: 10px;

    width: 350px;

    margin-bottom: 40px;

}


.profile input {

    padding: 8px;

}

</style>