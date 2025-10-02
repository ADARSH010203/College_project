import React from 'react'
import { Routes, Route } from 'react-router-dom'
import HomePage from './pages/index.jsx'
import LoginPage from './pages/login.jsx'
import DashboardPage from './pages/dashboard.jsx'
import AnalysisPage from './pages/analysis/[id].jsx'

function App() {
  return (
    <div className="min-h-screen bg-gray-50">
      <Routes>
        <Route path="/" element={<HomePage />} />
        <Route path="/login" element={<LoginPage />} />
        <Route path="/dashboard" element={<DashboardPage />} />
        <Route path="/analysis/:id" element={<AnalysisPage />} />
      </Routes>
    </div>
  )
}

export default App