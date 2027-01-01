import { defineConfig } from "vite";
import react from "@vitejs/plugin-react";
const backend = process.env.CROPSE_BACKEND_URL || "http://127.0.0.1:8000";

export default defineConfig({
  plugins: [react()],
  server: {
    port: 4000,
    strictPort: true,
    host: process.env.CROPSE_HOST || "0.0.0.0",
    proxy: {"/api": {target: backend, changeOrigin: true}}
  }
});
