# Frontend conventions
Scaffold once, from this folder:
    npm create vite@latest . -- --template react-ts
    npm install @xyflow/react recharts framer-motion
Then add Tailwind and shadcn/ui following their current Vite guides.
(Move this file aside first if the scaffolder asks to empty the folder.)

- Screens, in order: run input, live agent graph (React Flow), step inspector, approval queue, results.
- Data comes only from the backend (REST and SSE). Proxy `/api` to port 8000 in Vite.
- Always show loading, empty and error states.
- One strong screen beats five weak ones.
