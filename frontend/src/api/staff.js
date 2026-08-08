import api from "./axios";

export async function getAllStaff() {
    const response = await api.get("/admin/staff");
    return response.data;
}

export async function createStaff(data) {
    const response = await api.post("/admin/staff", data);
    return response.data;
}

export async function updateStaff(id, data) {
    const response = await api.put(`/admin/staff/${id}`, data);
    return response.data;
}

export async function activateStaff(id) {
    const response = await api.put(`/admin/staff/${id}/activate`);
    return response.data;
}

export async function deactivateStaff(id) {
    const response = await api.put(`/admin/staff/${id}/deactivate`);
    return response.data;
}

export async function searchStaff(keyword) {
    const response = await api.get("/admin/staff/search", {
        params: {
            keyword
        }
    });

    return response.data;
}

export async function getStaffDashboard() {
    const response = await api.get("/staff/dashboard");
    return response.data;
}

export async function updateSlots(id, available_slots) {
    const response = await api.put(`/staff/treks/${id}/slots`, {
        available_slots
    });

    return response.data;
}

export async function updateProgress(id, trek_status) {
    const response = await api.put(`/staff/treks/${id}/progress`, {
        trek_status
    });

    return response.data;
}

export async function getParticipants(id) {
    const response = await api.get(
        `/staff/treks/${id}/participants`
    );

    return response.data;
}

export async function updateBookingStatus(
    booking_id,
    booking_status
) {
    const response = await api.put(
        `/staff/bookings/${booking_id}/status`,
        {
            booking_status
        }
    );

    return response.data;
}