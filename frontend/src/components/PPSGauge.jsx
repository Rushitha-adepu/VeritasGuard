const PPSGauge = ({ score, riskLevel, riskColor }) => {
  const getColor = () => {
    if (score <= 30) return '#10b981' // green
    if (score <= 60) return '#f59e0b' // yellow
    return '#ef4444' // red
  }

  const circumference = 2 * Math.PI * 90
  const offset = circumference - (score / 100) * circumference

  return (
    <div className="text-center">
      <h3 className="text-xl font-bold text-white mb-6">Psychological Persuasion Score</h3>
      <div className="relative inline-block">
        <svg className="transform -rotate-90 w-64 h-64">
          {/* Background circle */}
          <circle
            cx="128"
            cy="128"
            r="90"
            stroke="rgba(255, 255, 255, 0.1)"
            strokeWidth="20"
            fill="none"
          />
          {/* Progress circle */}
          <circle
            cx="128"
            cy="128"
            r="90"
            stroke={getColor()}
            strokeWidth="20"
            fill="none"
            strokeDasharray={circumference}
            strokeDashoffset={offset}
            strokeLinecap="round"
            className="transition-all duration-1000"
          />
        </svg>
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="text-center">
            <div className="text-6xl font-bold text-white mb-2">{Math.round(score)}</div>
            <div className="text-sm text-gray-400">out of 100</div>
          </div>
        </div>
      </div>
      <div className={`mt-4 text-lg font-semibold`} style={{ color: getColor() }}>
        {riskLevel}
      </div>
    </div>
  )
}

export default PPSGauge
