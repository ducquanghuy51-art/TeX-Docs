import react from '@vitejs/plugin-react'
import { defineConfig } from 'vite'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  // Demo projects (../demos) and style packages (../builtin_packages) live outside ui/.
  server: { fs: { allow: ['..'] } },
})
