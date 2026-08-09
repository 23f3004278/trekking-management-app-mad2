import api from "./axios";

export async function getAllBookings() {
    const response = await api.get("/admin/bookings");
    return response.data;
}

export async function searchBookings(keyword) {
    const response = await api.get("/admin/bookings/search", {
        params: {
            keyword
        }
    });

    return response.data;
}

