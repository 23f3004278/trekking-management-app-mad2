import api from "./axios";

export async function getReports() {

    const response = await api.get("/admin/reports");

    return response.data;

}