import api from "./axios";

export async function getAllTreks() {
    const response = await api.get("/admin/treks/all");
    return response.data;
}

export async function createTrek(data) {
    const response = await api.post("/admin/treks", data);
    return response.data;
}

export async function updateTrek(trekId, data) {
    const response = await api.put(`/admin/treks/${trekId}`, data);
    return response.data;
}

export async function deleteTrek(trekId) {
    const response = await api.delete(`/admin/treks/${trekId}`);
    return response.data;
}

export async function searchTreks(keyword) {

    const response = await api.get("/admin/treks/search", {
        params: {
            keyword
        }
    });

    return response.data;

}