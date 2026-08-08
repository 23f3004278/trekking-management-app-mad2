<template>

    <div>

        <Navbar />

        <div class="container">

            <h2>Staff Dashboard</h2>

            <!-- SUMMARY -->

            <div class="cards">

                <div class="card">
                    <h3>Assigned Treks</h3>
                    <p>{{ dashboard.assigned_treks }}</p>
                </div>

                <div class="card">
                    <h3>Registered Trekkers</h3>
                    <p>{{ dashboard.registered_trekkers }}</p>
                </div>

            </div>


            <!-- TREKS -->

            <h3>My Assigned Treks</h3>

            <input
                v-model="searchText"
                type="text"
                placeholder="Search by trek name or status"
                class="search-input"
            />

            <table>

                <thead>

                    <tr>
                        <th>ID</th>
                        <th>Name</th>
                        <th>Location</th>
                        <th>Slots</th>
                        <th>Registered</th>
                        <th>Status</th>
                        <th>Actions</th>
                    </tr>

                </thead>

                <tbody>

                    <tr
                        v-for="trek in filteredTreks"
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

                            <input
                                v-model.number="trek.available_slots"
                                type="number"
                                min="0"
                                class="small-input"
                            >

                            <button
                                @click="saveSlots(trek)"
                            >
                                Update Slots
                            </button>

                        </td>

                        <td>
                            {{ trek.registered_trekkers }}
                        </td>

                        <td>
                            {{ trek.trek_status }}
                        </td>

                        <td>

                            <button
                                @click="viewParticipants(trek)"
                            >
                                Participants
                            </button>

                            <select
                                v-model="trek.new_status"
                                @change="changeProgress(trek)"
                            >

                                <option value="">
                                    Update Status
                                </option>

                                <option value="started">
                                    Started
                                </option>

                                <option value="ongoing">
                                    Ongoing
                                </option>

                                <option value="completed">
                                    Completed
                                </option>

                                <option value="open">
                                    Open
                                </option>

                                <option value="closed">
                                    Closed
                                </option>

                            </select>

                        </td>

                    </tr>

                </tbody>

            </table>


            <div
                v-if="selectedTrek"
                class="participants"
            >

                <h3>
                    Participants -
                    {{ selectedTrek.name }}
                </h3>

                <button @click="closeParticipants">
                    Close
                </button>

                <table>

                    <thead>

                        <tr>
                            <th>Booking ID</th>
                            <th>User ID</th>
                            <th>Name</th>
                            <th>Email</th>
                            <th>Booking Date</th>
                            <th>Booking Status</th>
                            <th>Payment</th>
                            <th>Action</th>
                        </tr>

                    </thead>

                    <tbody>

                        <tr
                            v-for="participant in participants"
                            :key="participant.booking_id"
                        >

                            <td>
                                {{ participant.booking_id }}
                            </td>

                            <td>
                                {{ participant.user_id }}
                            </td>

                            <td>
                                {{ participant.full_name }}
                            </td>

                            <td>
                                {{ participant.email }}
                            </td>

                            <td>
                                {{ participant.booking_date }}
                            </td>

                            <td>
                                {{ participant.booking_status }}
                            </td>

                            <td>
                                {{ participant.payment_status }}
                            </td>

                            <td>

                                <select
                                    v-model="participant.new_booking_status"
                                    @change="
                                        changeBookingStatus(
                                            participant
                                        )
                                    "
                                >

                                    <option value="">
                                        Change Status
                                    </option>

                                    <option value="pending">
                                        Pending
                                    </option>

                                    <option value="confirmed">
                                        Confirmed
                                    </option>

                                    <option value="cancelled">
                                        Cancelled
                                    </option>

                                    <option value="completed">
                                        Completed
                                    </option>

                                </select>

                            </td>

                        </tr>

                    </tbody>

                </table>

                <p v-if="participants.length === 0">
                    No participants found.
                </p>

            </div>

        </div>

    </div>

</template>


<script setup>
import { ref, onMounted, computed } from "vue";

import Navbar from "../../components/Navbar.vue";

import {
    getStaffDashboard,
    updateSlots,
    updateProgress,
    getParticipants,
    updateBookingStatus
} from "../../api/staff";


const dashboard = ref({

    assigned_treks: 0,

    registered_trekkers: 0,

    treks: []

});


const selectedTrek = ref(null);

const participants = ref([]);

const searchText = ref("");


const filteredTreks = computed(() => {

    const search = searchText.value.toLowerCase().trim();

    if (!search) {
        return dashboard.value.treks;
    }

    return dashboard.value.treks.filter(trek =>
        trek.name.toLowerCase().includes(search) ||
        trek.trek_status.toLowerCase().includes(search)
    );

});


async function loadDashboard() {

    try {

        const data = await getStaffDashboard();

        dashboard.value = data;

        dashboard.value.treks =
            dashboard.value.treks.map(trek => ({
                ...trek,
                new_status: ""
            }));

    } catch (error) {

        console.error(
            "Failed to load staff dashboard:",
            error
        );

    }

}


async function saveSlots(trek) {

    try {

        await updateSlots(
            trek.trek_id,
            trek.available_slots
        );

        alert("Slots updated successfully");

        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to update slots"
        );

    }

}


async function changeProgress(trek) {

    if (!trek.new_status) {
        return;
    }

    try {

        await updateProgress(
            trek.trek_id,
            trek.new_status
        );

        alert("Trek status updated successfully");

        trek.trek_status = trek.new_status;

        trek.new_status = "";

        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to update trek status"
        );

        trek.new_status = "";

    }

}


async function viewParticipants(trek) {

    try {

        selectedTrek.value = trek;

        participants.value =
            await getParticipants(trek.trek_id);

        participants.value =
            participants.value.map(participant => ({
                ...participant,
                new_booking_status: ""
            }));

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to load participants"
        );

    }

}


function closeParticipants() {

    selectedTrek.value = null;

    participants.value = [];

}


async function changeBookingStatus(participant) {

    if (!participant.new_booking_status) {
        return;
    }

    try {

        await updateBookingStatus(
            participant.booking_id,
            participant.new_booking_status
        );

        participant.booking_status =
            participant.new_booking_status;

        participant.new_booking_status = "";

        alert("Booking status updated");

        await loadDashboard();

    } catch (error) {

        console.error(error);

        alert(
            error.response?.data?.message ||
            "Failed to update booking status"
        );

        participant.new_booking_status = "";

    }

}


onMounted(loadDashboard);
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


table {

    width: 100%;

    border-collapse: collapse;

    margin-top: 20px;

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


select {

    padding: 6px;

}


.small-input {

    width: 70px;

    padding: 6px;

}


.participants {

    margin-top: 40px;

    padding: 20px;

    border: 1px solid #ccc;

}

</style>