import { defineConfig } from "vite";

export default defineConfig({
    build: {
        sourcemap: true,
    },
    server: {
        proxy: {
            "/api": {
                target: "http://localhost:3001",
                changeOrigin: true,
                secure: false,
                ws: true,
            },
        },
        allowedHosts: ["discord-activity.chal.fallctf.com"],
        port: 1337,
        host: true,
    },
});
