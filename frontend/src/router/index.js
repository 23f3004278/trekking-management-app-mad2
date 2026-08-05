import { createRouter, createWebHistory } from "vue-router";

import LoginView from "../views/LoginView.vue";
import RegisterView from "../views/RegisterView.vue";

import AdminDashboard from "../views/admin/AdminDashboard.vue";
import StaffDashboard from "../views/staff/StaffDashboard.vue";
import UserDashboard from "../views/user/UserDashboard.vue";
import TrekManagement from "../views/admin/TrekManagement.vue";
import StaffManagement from "../views/admin/StaffManagement.vue";
import UserManagement from "../views/admin/UserManagement.vue";
import BookingManagement from "../views/admin/BookingManagement.vue";
import Participants from "../views/staff/Participants.vue";
import Reports from "../views/admin/Reports.vue";

const routes = [
    {
        path: "/",
        redirect: "/login"
    },
    {
        path: "/login",
        component: LoginView
    },
    {
        path: "/register",
        component: RegisterView
    },
    {
        path: "/admin-dashboard",
        component: AdminDashboard,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },
    {
        path: "/staff-dashboard",
        component: StaffDashboard,
        meta: {
            requiresAuth: true,
            role: "trek staff"
        }
    },
    {
        path: "/trekker-dashboard",
        component: UserDashboard,
        meta: {
            requiresAuth: true,
            role: "trekker"
        }
    },
    {
        path: "/admin/treks",
        component: TrekManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },
    {
        path: "/admin/staff",
        component: StaffManagement,
        meta:{
            requiresAuth:true,
            role:"admin"
        }
    },
    {
        path: "/admin/users",
        component: UserManagement,
        meta: {
            requiresAuth: true,
            role: "admin"
        }
    },
    {
        path: "/admin/bookings",
        component: BookingManagement,
        meta:{
            requiresAuth:true,
            role:"admin"
        }
    },
    {
        path: "/staff/participants/:id",
        component: Participants,
        meta:{
            requiresAuth:true,
            role:"trek staff"
        }
    },
    {
        path: "/admin/reports",
        component: Reports,
        meta:{
            requiresAuth:true,
            role:"admin"
        }
    },
];

const router = createRouter({
    history: createWebHistory(),
    routes
});

router.beforeEach((to, from, next) => {

    const token = localStorage.getItem("access_token");
    const role = localStorage.getItem("role");

    if (to.meta.requiresAuth && !token) {
        return next("/login");
    }

    if (to.meta.role && role !== to.meta.role) {

        if (role === "admin") {
            return next("/admin-dashboard");
        }

        if (role === "trek staff") {
            return next("/staff-dashboard");
        }

        if (role === "trekker") {
            return next("/trekker-dashboard");
        }

        return next("/login");
    }

    next();
});

export default router;