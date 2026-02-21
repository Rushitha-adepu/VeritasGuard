import axios from 'axios'

// Backend now runs on port 8001 by default
const API_BASE_URL = import.meta.env.VITE_API_URL || 'http://localhost:8001'

const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'multipart/form-data',
  },
})

export const analyzeMedia = async (file, mediaType = null) => {
  const formData = new FormData()
  formData.append('file', file)
  if (mediaType) {
    formData.append('media_type', mediaType)
  }

  const response = await api.post('/api/analyze', formData)
  return response.data
}

export const analyzeText = async (text) => {
  const response = await api.post('/api/analyze-text', { text }, {
    headers: {
      'Content-Type': 'application/json',
    },
  })
  return response.data
}

export default api
