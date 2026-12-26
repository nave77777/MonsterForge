import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

const api = process.env.MF_API ?? 'http://localhost:4400';

export default defineConfig({
  plugins: [react()],
  server: {
    port: 5173,
    proxy: {
      '/api': api,
      '/files': api,
    },
  },
  build: {
    chunkSizeWarningLimit: 1600,
    rollupOptions: {
      output: {
        manualChunks: (id: string) =>
          /node_modules[\\/]three[\\/]/.test(id) ? 'three' : /node_modules[\\/]@react-three[\\/]/.test(id) ? 'r3f' : undefined,
      },
    },
  },
});
