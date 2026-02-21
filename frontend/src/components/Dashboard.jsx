import PPSGauge from './PPSGauge'
import ScoreBreakdown from './ScoreBreakdown'
import EmotionChart from './EmotionChart'
import DetailsPanel from './DetailsPanel'

const Dashboard = ({ result, onNewAnalysis }) => {
  const getRiskColor = (riskLevel) => {
    if (riskLevel.includes('Low')) return 'text-green-400'
    if (riskLevel.includes('Moderate')) return 'text-yellow-400'
    return 'text-red-400'
  }

  return (
    <div className="max-w-7xl mx-auto space-y-6">
      {/* Header with PPS Score */}
      <div className="bg-white/10 backdrop-blur-lg rounded-2xl shadow-2xl p-8 border border-white/20">
        <div className="flex justify-between items-start mb-6">
          <div>
            <h2 className="text-3xl font-bold text-white mb-2">Analysis Results</h2>
            <p className="text-gray-300">
              {result.filename || 'Text Analysis'}
            </p>
          </div>
          <button
            onClick={onNewAnalysis}
            className="px-6 py-2 bg-blue-600 text-white rounded-lg hover:bg-blue-700 transition-colors"
          >
            New Analysis
          </button>
        </div>

        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* PPS Gauge */}
          <div className="lg:col-span-1">
            <PPSGauge 
              score={result.pps} 
              riskLevel={result.risk_level}
              riskColor={result.risk_color}
            />
          </div>

          {/* Score Breakdown */}
          <div className="lg:col-span-2">
            <ScoreBreakdown 
              scores={result.scores}
              breakdown={result.breakdown}
            />
          </div>
        </div>

        {/* Risk Level Badge */}
        <div className="mt-6 text-center">
          <span className={`inline-block px-6 py-3 rounded-full text-xl font-bold ${getRiskColor(result.risk_level)} bg-white/10`}>
            {result.risk_level}
          </span>
        </div>
      </div>

      {/* Charts and Details */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Emotion Chart */}
        {result.details?.emotion_details && (
          <div className="bg-white/10 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
            <h3 className="text-2xl font-bold text-white mb-4">Emotional Analysis</h3>
            <EmotionChart emotionDetails={result.details.emotion_details} />
          </div>
        )}

        {/* Details Panel */}
        <div className="bg-white/10 backdrop-blur-lg rounded-2xl shadow-2xl p-6 border border-white/20">
          <h3 className="text-2xl font-bold text-white mb-4">Detailed Breakdown</h3>
          <DetailsPanel details={result.details} />
        </div>
      </div>
    </div>
  )
}

export default Dashboard
