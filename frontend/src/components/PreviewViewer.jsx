import React, { useState } from 'react'

function PreviewViewer({ fileUrl, captions, objectDetections }) {
  const [showHighlights, setShowHighlights] = useState(true)
  
  return (
    <div className="bg-white rounded-lg shadow-md p-4">
      <div className="flex justify-between items-center mb-4">
        <h2 className="text-lg font-semibold">Document Preview</h2>
        <label className="flex items-center">
          <input
            type="checkbox"
            checked={showHighlights}
            onChange={(e) => setShowHighlights(e.target.checked)}
            className="rounded text-indigo-600 focus:ring-indigo-500"
          />
          <span className="ml-2 text-sm text-gray-600">Show Highlights</span>
        </label>
      </div>
      
      <div className="relative border border-gray-200 rounded-lg overflow-hidden">
        {fileUrl ? (
          <img 
            src={fileUrl} 
            alt="Document preview" 
            className="w-full h-auto max-h-96 object-contain"
          />
        ) : (
          <div className="bg-gray-100 border-2 border-dashed rounded-xl w-full h-64 flex items-center justify-center">
            <span className="text-gray-500">Preview not available</span>
          </div>
        )}
        
        {showHighlights && objectDetections && objectDetections.length > 0 && (
          <div className="absolute inset-0 pointer-events-none">
            {/* This is a placeholder for object detection highlights */}
            <div className="absolute top-1/4 left-1/4 w-16 h-16 border-2 border-red-500 rounded"></div>
            <div className="absolute top-1/2 left-1/2 w-20 h-20 border-2 border-red-500 rounded"></div>
          </div>
        )}
      </div>
      
      {captions && captions.length > 0 && (
        <div className="mt-4">
          <h3 className="text-md font-medium mb-2">Image Captions</h3>
          <ul className="list-disc pl-5 space-y-1">
            {captions.map((caption, index) => (
              <li key={index} className="text-sm text-gray-600">{caption}</li>
            ))}
          </ul>
        </div>
      )}
      
      {objectDetections && objectDetections.length > 0 && (
        <div className="mt-4">
          <h3 className="text-md font-medium mb-2">Detected Objects</h3>
          <div className="flex flex-wrap gap-2">
            {objectDetections.map((object, index) => (
              <span 
                key={index} 
                className="inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium bg-indigo-100 text-indigo-800"
              >
                {object}
              </span>
            ))}
          </div>
        </div>
      )}
    </div>
  )
}

export default PreviewViewer