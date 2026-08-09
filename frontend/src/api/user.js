import api from "./axios";


export async function getAllUsers() {

    const response = await api.get("/admin/users");

    return response.data;

}


export async function activateUser(id) {

    const response = await api.put(
        `/admin/users/${id}/activate`
    );

    return response.data;

}


export async function deactivateUser(id) {

    const response = await api.put(
        `/admin/users/${id}/deactivate`
    );

    return response.data;

}


export async function searchUsers(keyword) {

    const response = await api.get(
        "/admin/users/search",
        {
            params: {
                keyword
            }
        }
    );

    return response.data;

}


export async function getUserDashboard() {

    const response = await api.get("/user/dashboard");

    return response.data;

}


export async function getAvailableTreks() {

    const response = await api.get("/user/treks");

    return response.data;

}


export async function searchTreks(
    keyword,
    difficulty,
    location,
    duration
) {

    const response = await api.get(
        "/user/treks/search",
        {
            params: {
                keyword,
                difficulty,
                location,
                duration
            }
        }
    );

    return response.data;

}


export async function bookTrek(trek_id) {

    const response = await api.post(
        "/user/bookings",
        {
            trek_id
        }
    );

    return response.data;

}


export async function getBookings() {

    const response = await api.get(
        "/user/bookings"
    );

    return response.data;

}


export async function getTrekkingHistory() {

    const response = await api.get(
        "/user/history"
    );

    return response.data;

}


export async function updateProfile(data) {

    const response = await api.put(
        "/user/profile",
        data
    );

    return response.data;

}


export async function cancelBooking(booking_id) {

    const response = await api.delete(
        `/user/bookings/${booking_id}`
    );

    return response.data;

}

export async function exportTrekkingHistory() {

    const response = await api.post(
        "/user/history/export"
    );

    return response.data;
}