import React, { useState, useEffect } from 'react'

function DashboardPage() {
  const [uploads, setUploads] = useState([])
  
  useEffect(() => {
    // TODO: Fetch user's uploads from backend
    // This is placeholder data
    setUploads([
      {
        id: 1,
        filename: 'recipe_sample.jpg',
        domain: 'Recipe',
        date: '2023-10-01',
        status: 'completed'
      },
      {
        id: 2,
        filename: 'prescription_sample.pdf',
        domain: 'Medicine',
        date: '2023-09-28',
        status: 'completed'
      }
    ])
  }, [])
  
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="flex justify-between items-center mb-8">
        <h1 className="text-3xl font-bold text-gray-800">My Uploads</h1>
        <button className="bg-indigo-600 text-white px-4 py-2 rounded-md hover:bg-indigo-700">
          Upload New Document
        </button>
      </div>
      
      <div className="bg-white shadow overflow-hidden sm:rounded-md">
        <ul className="divide-y divide-gray-200">
          {uploads.map((upload) => (
            <li key={upload.id}>
              <div className="px-4 py-4 sm:px-6">
                <div className="flex items-center justify-between">
                  <div className="text-sm font-medium text-indigo-600 truncate">
                    {upload.filename}
                  </div>
                  <div className="ml-2 flex-shrink-0 flex">
                    <span className="px-2 inline-flex text-xs leading-5 font-semibold rounded-full bg-green-100 text-green-800">
                      {upload.status}
                    </span>
                  </div>
                </div>
                <div className="mt-2 sm:flex sm:justify-between">
                  <div className="sm:flex">
                    <div className="mr-6 flex items-center text-sm text-gray-500">
                      Domain: {upload.domain}
                    </div>
                  </div>
                  <div className="flex items-center text-sm text-gray-500">
                    Uploaded on {upload.date}
                  </div>
                </div>
                <div className="mt-4">
                  <button 
                    onClick={() => window.location.href = `/analysis/${upload.id}`}
                    className="text-indigo-600 hover:text-indigo-900 text-sm font-medium"
                  >
                    View Analysis
                  </button>
                </div>
              </div>
            </li>
          ))}
        </ul>
      </div>
    </div>
  )
}

export default DashboardPage