import React, { useState } from 'react'

function SidePanelEntities({ entities, domain }) {
  const [activeTab, setActiveTab] = useState('entities')
  
  // Group entities by type based on domain
  const getEntityGroups = () => {
    if (!entities) return {}
    
    switch (domain.toLowerCase()) {
      case 'recipe':
        return {
          Ingredients: entities.ingredients || [],
          Steps: entities.steps || []
        }
      case 'medicine':
        return {
          Medications: entities.medications || []
        }
      case 'receipt':
        return {
          Items: entities.items || [],
          Summary: [
            `Merchant: ${entities.merchant || 'N/A'}`,
            `Date: ${entities.date || 'N/A'}`,
            `Total: $${entities.total || '0.00'}`
          ]
        }
      case 'law':
        return {
          Parties: entities.parties || [],
          Clauses: entities.key_clauses || [],
          Risks: entities.risks || []
        }
      default:
        return {
          Entities: Object.values(entities).flat()
        }
    }
  }
  
  const entityGroups = getEntityGroups()
  
  return (
    <div className="bg-white rounded-lg shadow-md">
      <div className="border-b border-gray-200">
        <nav className="-mb-px flex">
          <button
            className={`py-4 px-6 text-center border-b-2 font-medium text-sm ${
              activeTab === 'entities'
                ? 'border-indigo-500 text-indigo-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
            onClick={() => setActiveTab('entities')}
          >
            Entities
          </button>
          <button
            className={`py-4 px-6 text-center border-b-2 font-medium text-sm ${
              activeTab === 'export'
                ? 'border-indigo-500 text-indigo-600'
                : 'border-transparent text-gray-500 hover:text-gray-700 hover:border-gray-300'
            }`}
            onClick={() => setActiveTab('export')}
          >
            Export
          </button>
        </nav>
      </div>
      
      <div className="p-4">
        {activeTab === 'entities' ? (
          <div className="space-y-6">
            {Object.entries(entityGroups).map(([groupName, groupEntities]) => (
              <div key={groupName}>
                <h3 className="text-md font-medium text-gray-900 mb-2">{groupName}</h3>
                {groupEntities.length > 0 ? (
                  <ul className="space-y-2">
                    {groupEntities.map((entity, index) => (
                      <li key={index} className="text-sm text-gray-600">
                        {typeof entity === 'string' ? entity : JSON.stringify(entity)}
                      </li>
                    ))}
                  </ul>
                ) : (
                  <p className="text-sm text-gray-500">No {groupName.toLowerCase()} found</p>
                )}
              </div>
            ))}
          </div>
        ) : (
          <div className="space-y-4">
            <button className="w-full inline-flex justify-center items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50">
              <svg className="-ml-1 mr-2 h-5 w-5 text-gray-500" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M3 17a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm3.293-7.707a1 1 0 011.414 0L9 10.586V3a1 1 0 112 0v7.586l1.293-1.293a1 1 0 111.414 1.414l-3 3a1 1 0 01-1.414 0l-3-3a1 1 0 010-1.414z" clipRule="evenodd" />
              </svg>
              Export as JSON
            </button>
            <button className="w-full inline-flex justify-center items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50">
              <svg className="-ml-1 mr-2 h-5 w-5 text-gray-500" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M3 17a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm3.293-7.707a1 1 0 011.414 0L9 10.586V3a1 1 0 112 0v7.586l1.293-1.293a1 1 0 111.414 1.414l-3 3a1 1 0 01-1.414 0l-3-3a1 1 0 010-1.414z" clipRule="evenodd" />
              </svg>
              Export as CSV
            </button>
            <button className="w-full inline-flex justify-center items-center px-4 py-2 border border-gray-300 text-sm font-medium rounded-md text-gray-700 bg-white hover:bg-gray-50">
              <svg className="-ml-1 mr-2 h-5 w-5 text-gray-500" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
                <path fillRule="evenodd" d="M3 17a1 1 0 011-1h12a1 1 0 110 2H4a1 1 0 01-1-1zm3.293-7.707a1 1 0 011.414 0L9 10.586V3a1 1 0 112 0v7.586l1.293-1.293a1 1 0 111.414 1.414l-3 3a1 1 0 01-1.414 0l-3-3a1 1 0 010-1.414z" clipRule="evenodd" />
              </svg>
              Export as PDF
            </button>
          </div>
        )}
      </div>
    </div>
  )
}

export default SidePanelEntities