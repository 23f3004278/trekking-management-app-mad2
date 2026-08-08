import api from "./axios";

export async function getDashboard() {

    const response = await api.get("/admin/dashboard");

    return response.data;

}

export async function getReports() {
    const response = await api.get("/admin/reports");
    return response.data;
}