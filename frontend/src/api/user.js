import api from "./axios";

export async function getAllUsers() {

    const response = await api.get("/admin/users");

    return response.data;

}

export async function activateUser(id) {

    const response = await api.put(`/admin/users/${id}/activate`);

    return response.data;

}

export async function deactivateUser(id) {

    const response = await api.put(`/admin/users/${id}/deactivate`);

    return response.data;

}

export async function searchUsers(keyword) {
    const response = await api.get("/admin/users/search", {
        params: {
            keyword
        }
    });

    return response.data;
}