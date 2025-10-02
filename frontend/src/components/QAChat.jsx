import React, { useState } from 'react'
import { askQuestion } from '../utils/api.js'

function QAChat({ fileId }) {
  const [messages, setMessages] = useState([
    {
      id: 1,
      text: "Hello! I'm your document assistant. Ask me anything about this document.",
      isUser: false
    }
  ])
  const [inputValue, setInputValue] = useState('')
  const [isLoading, setIsLoading] = useState(false)
  const [error, setError] = useState(null)
  
  const handleSend = async () => {
    if (!inputValue.trim() || isLoading) return
    
    // Add user message
    const userMessage = {
      id: messages.length + 1,
      text: inputValue,
      isUser: true
    }
    
    setMessages(prev => [...prev, userMessage])
    setInputValue('')
    setIsLoading(true)
    setError(null)
    
    try {
      // Call QA API
      const response = await askQuestion({
        file_id: fileId,
        question: inputValue
      })
      
      const botMessage = {
        id: messages.length + 2,
        text: response.data.answer,
        isUser: false,
        sources: response.data.sources || [],
        confidence: response.data.confidence
      }
      
      setMessages(prev => [...prev, botMessage])
    } catch (err) {
      console.error('QA error:', err)
      const errorMessage = {
        id: messages.length + 2,
        text: err.response?.data?.detail || "Sorry, I couldn't process your question. Please try again.",
        isUser: false,
        error: true
      }
      setMessages(prev => [...prev, errorMessage])
      setError(err.response?.data?.detail || "Failed to get response")
    } finally {
      setIsLoading(false)
    }
  }
  
  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault()
      handleSend()
    }
  }
  
  return (
    <div className="bg-white rounded-lg shadow-md flex flex-col h-[500px]">
      <div className="border-b border-gray-200 p-4">
        <h2 className="text-lg font-semibold">Ask Questions</h2>
      </div>
      
      <div className="flex-1 overflow-y-auto p-4 space-y-4">
        {messages.map((message) => (
          <div 
            key={message.id} 
            className={`flex ${message.isUser ? 'justify-end' : 'justify-start'}`}
          >
            <div 
              className={`max-w-xs md:max-w-md px-4 py-2 rounded-lg ${
                message.isUser 
                  ? 'bg-indigo-600 text-white' 
                  : message.error
                  ? 'bg-red-100 text-red-800'
                  : 'bg-gray-100 text-gray-800'
              }`}
            >
              <p className="text-sm">{message.text}</p>
              {!message.isUser && message.sources && message.sources.length > 0 && (
                <div className="mt-2 text-xs opacity-75">
                  <p className="font-medium">Sources:</p>
                  <ul className="list-disc pl-4">
                    {message.sources.map((source, index) => (
                      <li key={index}>
                        Page {source.page}: "{source.snippet}"
                      </li>
                    ))}
                  </ul>
                </div>
              )}
              {!message.isUser && message.confidence && (
                <div className="mt-1 text-xs opacity-75">
                  Confidence: {(message.confidence * 100).toFixed(0)}%
                </div>
              )}
            </div>
          </div>
        ))}
        
        {isLoading && (
          <div className="flex justify-start">
            <div className="bg-gray-100 text-gray-800 px-4 py-2 rounded-lg">
              <div className="flex space-x-2">
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce"></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.2s' }}></div>
                <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0.4s' }}></div>
              </div>
            </div>
          </div>
        )}
        
        {error && (
          <div className="flex justify-center">
            <div className="bg-red-50 text-red-700 px-4 py-2 rounded-lg text-sm">
              Error: {error}
            </div>
          </div>
        )}
      </div>
      
      <div className="border-t border-gray-200 p-4">
        <div className="flex">
          <textarea
            value={inputValue}
            onChange={(e) => setInputValue(e.target.value)}
            onKeyPress={handleKeyPress}
            placeholder="Ask a question about this document..."
            className="flex-1 border border-gray-300 rounded-l-lg py-2 px-4 focus:outline-none focus:ring-2 focus:ring-indigo-500 focus:border-indigo-500"
            rows="2"
            disabled={isLoading}
          />
          <button
            onClick={handleSend}
            disabled={isLoading || !inputValue.trim()}
            className="bg-indigo-600 text-white px-4 rounded-r-lg hover:bg-indigo-700 disabled:opacity-50 disabled:cursor-not-allowed"
          >
            <svg className="h-5 w-5" xmlns="http://www.w3.org/2000/svg" viewBox="0 0 20 20" fill="currentColor">
              <path d="M10.894 2.553a1 1 0 00-1.788 0l-7 14a1 1 0 001.169 1.409l5-1.429A1 1 0 009 15.571V11a1 1 0 112 0v4.571a1 1 0 00.725.962l5 1.428a1 1 0 001.17-1.408l-7-14z" />
            </svg>
          </button>
        </div>
      </div>
    </div>
  )
}

export default QAChat