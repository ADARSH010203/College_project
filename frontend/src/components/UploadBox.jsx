import React, { useState } from 'react'
import ProgressBar from './ProgressBar.jsx'
import { uploadFile } from '../utils/api.js'

function UploadBox() {
  const [file, setFile] = useState(null)
  const [domainHint, setDomainHint] = useState('')
  const [isDragging, setIsDragging] = useState(false)
  const [uploadStatus, setUploadStatus] = useState(null) // null, 'uploading', 'completed', 'error'
  const [taskId, setTaskId] = useState(null)
  const [error, setError] = useState(null)
  
  const handleDragOver = (e) => {
    e.preventDefault()
    setIsDragging(true)
  }
  
  const handleDragLeave = () => {
    setIsDragging(false)
  }
  
  const handleDrop = (e) => {
    e.preventDefault()
    setIsDragging(false)
    
    if (e.dataTransfer.files && e.dataTransfer.files[0]) {
      setFile(e.dataTransfer.files[0])
    }
  }
  
  const handleFileChange = (e) => {
    if (e.target.files && e.target.files[0]) {
      setFile(e.target.files[0])
    }
  }
  
  const handleUpload = async () => {
    if (!file) return
    
    setUploadStatus('uploading')
    setError(null)
    
    try {
      // Create FormData for file upload
      const formData = new FormData()
      formData.append('file', file)
      if (domainHint) {
        formData.append('domain_hint', domainHint)
      }
      
      // Upload file to backend
      const response = await uploadFile(formData)
      
      setUploadStatus('completed')
      setTaskId(response.data.task_id)
    } catch (err) {
      console.error('Upload error:', err)
      setUploadStatus('error')
      setError(err.response?.data?.detail || 'Failed to upload file')
    }
  }
  
  const handleUseCamera = () => {
    // TODO: Implement camera capture functionality
    alert('Camera capture functionality would be implemented here')
  }
  
  return (
    <div className="bg-white rounded-lg shadow-md p-6">
      <div 
        className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
          isDragging ? 'border-indigo-500 bg-indigo-50' : 'border-gray-300 hover:border-gray-400'
        }`}
        onDragOver={handleDragOver}
        onDragLeave={handleDragLeave}
        onDrop={handleDrop}
        onClick={() => document.getElementById('file-input').click()}
      >
        <input
          id="file-input"
          type="file"
          className="hidden"
          onChange={handleFileChange}
          accept="image/*,application/pdf,.docx,text/plain"
        />
        
        <svg className="mx-auto h-12 w-12 text-gray-400" stroke="currentColor" fill="none" viewBox="0 0 48 48">
          <path d="M28 8H12a4 4 0 00-4 4v20m32-12v8m0 0v8a4 4 0 01-4 4H12a4 4 0 01-4-4v-4m32-4l-3.172-3.172a4 4 0 00-5.656 0L28 28M8 32l9.172-9.172a4 4 0 015.656 0L28 28m0 0l4 4m4-24h8m-4-4v8m-12 4h.02" strokeWidth="2" strokeLinecap="round" strokeLinejoin="round" />
        </svg>
        
        <p className="mt-2 text-sm text-gray-600">
          <span className="font-medium text-indigo-600">Click to upload</span> or drag and drop
        </p>
        <p className="text-xs text-gray-500">
          JPG, PNG, PDF, DOCX, or TXT up to 10MB
        </p>
        
        {file && (
          <div className="mt-4 text-sm text-gray-600">
            Selected file: {file.name}
          </div>
        )}
      </div>
      
      <div className="mt-4">
        <label htmlFor="domain-hint" className="block text-sm font-medium text-gray-700">
          Domain Hint (Optional)
        </label>
        <select
          id="domain-hint"
          className="mt-1 block w-full pl-3 pr-10 py-2 text-base border-gray-300 focus:outline-none focus:ring-indigo-500 focus:border-indigo-500 sm:text-sm rounded-md"
          value={domainHint}
          onChange={(e) => setDomainHint(e.target.value)}
        >
          <option value="">Auto-detect</option>
          <option value="recipe">Recipe</option>
          <option value="medicine">Medicine</option>
          <option value="receipt">Receipt/Invoice</option>
          <option value="law">Law/Contract</option>
          <option value="general">General</option>
        </select>
      </div>
      
      <div className="mt-6 flex flex-col sm:flex-row gap-3">
        <button
          type="button"
          className="flex-1 inline-flex items-center justify-center px-4 py-2 border border-transparent text-sm font-medium rounded-md shadow-sm text-white bg-indigo-600 hover:bg-indigo-700 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
          onClick={handleUpload}
          disabled={!file || uploadStatus === 'uploading'}
        >
          {uploadStatus === 'uploading' ? 'Uploading...' : 'Upload Document'}
        </button>
        
        <button
          type="button"
          className="flex-1 inline-flex items-center justify-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md shadow-sm text-gray-700 bg-white hover:bg-gray-50 focus:outline-none focus:ring-2 focus:ring-offset-2 focus:ring-indigo-500"
          onClick={handleUseCamera}
        >
          <svg className="-ml-1 mr-2 h-5 w-5 text-gray-500" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
            <path fillRule="evenodd" d="M4 5a2 2 0 00-2 2v8a2 2 0 002 2h12a2 2 0 002-2V7a2 2 0 00-2-2h-1.586a1 1 0 01-.707-.293l-1.121-1.121A2 2 0 0011.172 3H8.828a2 2 0 00-1.414.586L6.293 4.707A1 1 0 015.586 5H4zm6 9a3 3 0 100-6 3 3 0 000 6z" clipRule="evenodd" />
          </svg>
          Use Camera
        </button>
      </div>
      
      {uploadStatus === 'uploading' && (
        <div className="mt-6">
          <ProgressBar progress={50} />
          <p className="text-center text-sm text-gray-500 mt-2">Processing your document...</p>
        </div>
      )}
      
      {uploadStatus === 'error' && error && (
        <div className="mt-6 bg-red-50 p-4 rounded-md">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-red-800">Upload failed</h3>
              <div className="mt-2 text-sm text-red-700">
                <p>{error}</p>
              </div>
            </div>
          </div>
        </div>
      )}
      
      {uploadStatus === 'completed' && taskId && (
        <div className="mt-6 bg-green-50 p-4 rounded-md">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-green-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zm3.707-9.293a1 1 0 00-1.414-1.414L9 10.586 7.707 9.293a1 1 0 00-1.414 1.414l2 2a1 1 0 001.414 0l4-4z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <h3 className="text-sm font-medium text-green-800">Upload successful!</h3>
              <div className="mt-2 text-sm text-green-700">
                <p>Your document is being processed. Task ID: {taskId}</p>
              </div>
              <div className="mt-4">
                <button
                  onClick={() => window.location.href = `/analysis/${taskId}`}
                  className="text-sm font-medium text-green-800 hover:text-green-900"
                >
                  View Analysis
                </button>
              </div>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

export default UploadBox