import { useState } from 'react'
import { analyzeMedia, analyzeText } from '../services/api'

const UploadSection = ({ onAnalysisComplete, loading, setLoading }) => {
  const [file, setFile] = useState(null)
  const [textInput, setTextInput] = useState('')
  const [uploadMode, setUploadMode] = useState('file') // 'file' or 'text'
  const [error, setError] = useState(null)

  const handleFileChange = (e) => {
    const selectedFile = e.target.files[0]
    if (selectedFile) {
      setFile(selectedFile)
      setError(null)
    }
  }

  const handleFileUpload = async () => {
    if (!file) {
      setError('Please select a file')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const result = await analyzeMedia(file)
      onAnalysisComplete(result)
    } catch (err) {
      setError(err.response?.data?.detail || 'Analysis failed. Please try again.')
      console.error('Upload error:', err)
    } finally {
      setLoading(false)
    }
  }

  const handleTextAnalysis = async () => {
    if (!textInput.trim()) {
      setError('Please enter some text')
      return
    }

    setLoading(true)
    setError(null)

    try {
      const result = await analyzeText(textInput)
      onAnalysisComplete(result)
    } catch (err) {
      setError(err.response?.data?.detail || 'Analysis failed. Please try again.')
      console.error('Text analysis error:', err)
    } finally {
      setLoading(false)
    }
  }

  return (
    <div className="max-w-4xl mx-auto">
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl shadow-2xl p-8 border border-white/20">
        <div className="mb-6">
          <div className="flex gap-4 mb-4">
            <button
              onClick={() => setUploadMode('file')}
              className={`px-6 py-2 rounded-lg font-semibold transition-all ${
                uploadMode === 'file'
                  ? 'bg-blue-600 text-white'
                  : 'bg-white/10 text-gray-300 hover:bg-white/20'
              }`}
            >
              Upload Media
            </button>
            <button
              onClick={() => setUploadMode('text')}
              className={`px-6 py-2 rounded-lg font-semibold transition-all ${
                uploadMode === 'text'
                  ? 'bg-blue-600 text-white'
                  : 'bg-white/10 text-gray-300 hover:bg-white/20'
              }`}
            >
              Analyze Text
            </button>
          </div>
        </div>

        {uploadMode === 'file' ? (
          <div className="space-y-6">
            <div className="border-2 border-dashed border-gray-400 rounded-xl p-12 text-center hover:border-blue-500 transition-colors">
              <input
                type="file"
                id="file-upload"
                className="hidden"
                accept="video/*,audio/*,.txt"
                onChange={handleFileChange}
              />
              <label
                htmlFor="file-upload"
                className="cursor-pointer flex flex-col items-center"
              >
                <svg
                  className="w-16 h-16 text-gray-400 mb-4"
                  fill="none"
                  stroke="currentColor"
                  viewBox="0 0 24 24"
                >
                  <path
                    strokeLinecap="round"
                    strokeLinejoin="round"
                    strokeWidth={2}
                    d="M7 16a4 4 0 01-.88-7.903A5 5 0 1115.9 6L16 6a5 5 0 011 9.9M15 13l-3-3m0 0l-3 3m3-3v12"
                  />
                </svg>
                <span className="text-gray-300 text-lg font-semibold">
                  Click to upload or drag and drop
                </span>
                <span className="text-gray-400 text-sm mt-2">
                  Video (MP4, AVI), Audio (MP3, WAV), or Text (TXT)
                </span>
              </label>
            </div>

            {file && (
              <div className="bg-white/5 rounded-lg p-4">
                <p className="text-white font-medium">Selected: {file.name}</p>
                <p className="text-gray-400 text-sm">
                  Size: {(file.size / 1024 / 1024).toFixed(2)} MB
                </p>
              </div>
            )}

            <button
              onClick={handleFileUpload}
              disabled={!file || loading}
              className="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white py-4 rounded-lg font-bold text-lg hover:from-blue-700 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all transform hover:scale-105"
            >
              {loading ? 'Analyzing...' : 'Analyze Media'}
            </button>
          </div>
        ) : (
          <div className="space-y-6">
            <textarea
              value={textInput}
              onChange={(e) => setTextInput(e.target.value)}
              placeholder="Enter text to analyze for manipulation patterns and emotional intensity..."
              className="w-full h-48 bg-white/10 border border-white/20 rounded-lg p-4 text-white placeholder-gray-400 focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none"
            />
            <button
              onClick={handleTextAnalysis}
              disabled={!textInput.trim() || loading}
              className="w-full bg-gradient-to-r from-blue-600 to-purple-600 text-white py-4 rounded-lg font-bold text-lg hover:from-blue-700 hover:to-purple-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all transform hover:scale-105"
            >
              {loading ? 'Analyzing...' : 'Analyze Text'}
            </button>
          </div>
        )}

        {error && (
          <div className="mt-4 bg-red-500/20 border border-red-500 rounded-lg p-4 text-red-200">
            {error}
          </div>
        )}
      </div>
    </div>
  )
}

export default UploadSection
