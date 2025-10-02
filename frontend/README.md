# Frontend Documentation

## Overview
This is the frontend application for the multi-domain document & image analysis platform. It provides a responsive user interface for uploading documents, viewing analysis results, and interacting with the AI through a chat interface.

## Tech Stack
- **Framework**: React with Vite
- **Routing**: React Router
- **Styling**: Tailwind CSS
- **HTTP Client**: Axios
- **Build Tool**: Vite

## Features
- User authentication (register/login)
- Drag and drop file upload with camera capture option
- Document preview with visual highlights
- Entity extraction display grouped by domain
- Interactive QA chat interface
- Export functionality (JSON, CSV, PDF)
- Responsive design for mobile and desktop

## Pages
1. **Home Page** - Main upload interface with domain selection
2. **Login Page** - User authentication
3. **Dashboard** - List of user's uploaded documents
4. **Analysis Page** - Detailed view of document analysis results

## Components
- **UploadBox** - Drag and drop file upload with domain selection
- **ProgressBar** - Visual progress indicator
- **PreviewViewer** - Document preview with highlights
- **SidePanelEntities** - Entity extraction display with export options
- **QAChat** - Interactive question and answer interface
- **AuthForm** - Authentication form for login/register

## Development Setup

1. Install dependencies:
   ```bash
   npm install
   ```

2. Create a `.env` file with the following variables:
   ```
   VITE_API_BASE_URL=http://localhost:8000
   ```

3. Run the development server:
   ```bash
   npm run dev
   ```

4. Build for production:
   ```bash
   npm run build
   ```

## Environment Variables
- `VITE_API_BASE_URL` - Base URL for the backend API (default: http://localhost:8000)

## Project Structure
```
src/
  components/    - Reusable UI components
  pages/         - Page components mapped to routes
  utils/         - Utility functions and API clients
  App.jsx        - Main application component with routing
  main.jsx       - Application entry point
```