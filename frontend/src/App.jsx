import { useState } from 'react'
import UploadSection from './components/UploadSection'
import Dashboard from './components/Dashboard'
import './App.css'

function App() {
  const [analysisResult, setAnalysisResult] = useState(null)
  const [loading, setLoading] = useState(false)

  const handleAnalysisComplete = (result) => {
    setAnalysisResult(result)
  }

  const handleNewAnalysis = () => {
    setAnalysisResult(null)
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-900 via-gray-800 to-gray-900">
      <div className="container mx-auto px-4 py-8">
        <header className="text-center mb-8">
          <h1 className="text-5xl font-bold text-white mb-2">
            🛡️ Deepfake Psychological Impact Shield
          </h1>
          <p className="text-gray-300 text-lg">
            AI-powered system that detects deepfake media and evaluates psychological persuasion strength
          </p>
        </header>

        {!analysisResult ? (
          <UploadSection 
            onAnalysisComplete={handleAnalysisComplete}
            loading={loading}
            setLoading={setLoading}
          />
        ) : (
          <Dashboard 
            result={analysisResult}
            onNewAnalysis={handleNewAnalysis}
          />
        )}
      </div>
    </div>
  )
}

export default App
