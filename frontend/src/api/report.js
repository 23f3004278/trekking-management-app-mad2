import api from "./axios";

export async function getReports() {

    const response = await api.get("/admin/reports");

    return response.data;

}


export async function generateMonthlyReport() {

    const response = await api.post(
        "/admin/reports/monthly"
    );

    return response.data;
}