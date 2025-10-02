import React, { useState, useEffect } from 'react'
import { useParams } from 'react-router-dom'
import PreviewViewer from '../../components/PreviewViewer.jsx'
import SidePanelEntities from '../../components/SidePanelEntities.jsx'
import QAChat from '../../components/QAChat.jsx'
import { getAnalysis } from '../../utils/api.js'

function AnalysisPage() {
  const { id } = useParams()
  const [analysis, setAnalysis] = useState(null)
  const [loading, setLoading] = useState(true)
  const [error, setError] = useState(null)
  
  useEffect(() => {
    const fetchAnalysis = async () => {
      try {
        setLoading(true)
        const response = await getAnalysis(id)
        setAnalysis(response.data)
        setError(null)
      } catch (err) {
        console.error('Failed to fetch analysis:', err)
        setError(err.response?.data?.detail || 'Failed to load analysis')
      } finally {
        setLoading(false)
      }
    }
    
    if (id) {
      fetchAnalysis()
    }
  }, [id])
  
  if (loading) {
    return (
      <div className="flex justify-center items-center h-screen">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-gray-900"></div>
      </div>
    )
  }
  
  if (error) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="bg-red-50 border-l-4 border-red-400 p-4">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-red-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M10 18a8 8 0 100-16 8 8 0 000 16zM8.707 7.293a1 1 0 00-1.414 1.414L8.586 10l-1.293 1.293a1 1 0 101.414 1.414L10 11.414l1.293 1.293a1 1 0 001.414-1.414L11.414 10l1.293-1.293a1 1 0 00-1.414-1.414L10 8.586 8.707 7.293z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-red-700">
                <strong>Error:</strong> {error}
              </p>
            </div>
          </div>
        </div>
      </div>
    )
  }
  
  if (!analysis) {
    return (
      <div className="container mx-auto px-4 py-8">
        <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-yellow-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-yellow-700">
                No analysis data found for this file.
              </p>
            </div>
          </div>
        </div>
      </div>
    )
  }
  
  return (
    <div className="container mx-auto px-4 py-8">
      <div className="mb-6">
        <h1 className="text-3xl font-bold text-gray-800">{analysis.filename}</h1>
        <p className="text-gray-600">Domain: {analysis.domain} | Confidence: {(analysis.confidence * 100).toFixed(0)}%</p>
      </div>
      
      {analysis.domain === 'Medicine' || analysis.domain === 'Law' ? (
        <div className="bg-yellow-50 border-l-4 border-yellow-400 p-4 mb-6">
          <div className="flex">
            <div className="flex-shrink-0">
              <svg className="h-5 w-5 text-yellow-400" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M8.257 3.099c.765-1.36 2.722-1.36 3.486 0l5.58 9.92c.75 1.334-.213 2.98-1.742 2.98H4.42c-1.53 0-2.493-1.646-1.743-2.98l5.58-9.92zM11 13a1 1 0 11-2 0 1 1 0 012 0zm-1-8a1 1 0 00-1 1v3a1 1 0 002 0V6a1 1 0 00-1-1z" clipRule="evenodd" />
              </svg>
            </div>
            <div className="ml-3">
              <p className="text-sm text-yellow-700">
                <strong>Disclaimer:</strong> This content is informational only. Not a substitute for professional advice. Consult a qualified professional.
              </p>
            </div>
          </div>
        </div>
      ) : null}
      
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        <div className="lg:col-span-1">
          <PreviewViewer 
            fileUrl={analysis.url || `/uploads/${analysis.filename}`}
            captions={analysis.captions}
            objectDetections={analysis.object_detections}
          />
        </div>
        
        <div className="lg:col-span-1">
          <SidePanelEntities entities={analysis.entities} domain={analysis.domain} />
        </div>
        
        <div className="lg:col-span-1">
          <QAChat fileId={analysis.file_id} />
        </div>
      </div>
      
      <div className="mt-8 bg-white p-6 rounded-lg shadow">
        <h2 className="text-xl font-semibold mb-4">Full Text Extraction</h2>
        <div className="bg-gray-50 p-4 rounded">
          <p className="text-gray-700 whitespace-pre-wrap">{analysis.ocr_text}</p>
        </div>
      </div>
    </div>
  )
}

export default AnalysisPage