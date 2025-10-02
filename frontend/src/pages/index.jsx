import React from 'react'
import UploadBox from '../components/UploadBox.jsx'

function HomePage() {
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="text-center mb-12">
        <h1 className="text-4xl font-bold text-gray-800 mb-4">Document & Image Analysis</h1>
        <p className="text-lg text-gray-600 max-w-2xl mx-auto">
          Upload any document or image (jpg/png/pdf/docx/txt) and get instant analysis with AI-powered extraction
        </p>
      </div>
      
      <div className="max-w-2xl mx-auto">
        <UploadBox />
      </div>
      
      <div className="mt-16 grid grid-cols-1 md:grid-cols-3 gap-8">
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-xl font-semibold mb-2">Recipe Analysis</h3>
          <p className="text-gray-600">Extract ingredients, steps, and cooking instructions from recipe images</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-xl font-semibold mb-2">Medical Documents</h3>
          <p className="text-gray-600">Parse prescriptions and medical forms with medication extraction</p>
        </div>
        <div className="bg-white p-6 rounded-lg shadow-md">
          <h3 className="text-xl font-semibold mb-2">Legal Contracts</h3>
          <p className="text-gray-600">Identify key clauses, parties, and risks in legal documents</p>
        </div>
      </div>
    </div>
  )
}

export default HomePage