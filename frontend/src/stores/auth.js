import { defineStore } from "pinia";
import api from "../api/axios";

export const useAuthStore = defineStore("auth", {

    state: () => ({
        token: localStorage.getItem("access_token") || "",
        role: localStorage.getItem("role") || ""
    }),

    getters: {

        isLoggedIn: (state) => state.token !== ""

    },

    actions: {

        async login(credentials) {

            const response = await api.post("/login", credentials);

            this.token = response.data.access_token;
            this.role = response.data.role;

            localStorage.setItem("access_token", this.token);
            localStorage.setItem("role", this.role);

            return response.data;
        },

        async register(userData) {

            const response = await api.post(
                "/register",
                userData
            );

            return response.data;

        },

        logout() {

            this.token = "";
            this.role = "";

            localStorage.removeItem("access_token");
            localStorage.removeItem("role");

        }

    }

});