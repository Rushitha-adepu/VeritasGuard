const DetailsPanel = ({ details }) => {
  const renderManipulationDetails = () => {
    if (!details?.manipulation_details) return null

    const patterns = details.manipulation_details.detected_patterns || []
    const componentScores = details.manipulation_details.component_scores || {}

    return (
      <div className="mb-6">
        <h4 className="text-lg font-semibold text-white mb-3">Manipulation Patterns</h4>
        {patterns.length > 0 ? (
          <div className="space-y-2">
            {patterns.map((pattern, idx) => (
              <div key={idx} className="bg-white/5 rounded p-2">
                <span className="text-blue-400 font-medium">{pattern.type.replace('_', ' ')}</span>
                <span className="text-gray-400 ml-2">({pattern.count} occurrences)</span>
              </div>
            ))}
          </div>
        ) : (
          <p className="text-gray-400 text-sm">No manipulation patterns detected</p>
        )}
        {Object.keys(componentScores).length > 0 && (
          <div className="mt-4 space-y-1">
            {Object.entries(componentScores).map(([key, value]) => (
              <div key={key} className="flex justify-between text-sm">
                <span className="text-gray-400">{key.replace('_', ' ')}</span>
                <span className="text-white">{value.toFixed(1)}</span>
              </div>
            ))}
          </div>
        )}
      </div>
    )
  }

  const renderViralityDetails = () => {
    if (!details?.virality_details) return null

    const factors = details.virality_details.factors || {}

    return (
      <div className="mb-6">
        <h4 className="text-lg font-semibold text-white mb-3">Virality Factors</h4>
        <div className="space-y-2">
          {Object.entries(factors).map(([factor, score]) => (
            <div key={factor} className="bg-white/5 rounded p-2">
              <div className="flex justify-between items-center">
                <span className="text-gray-300 capitalize">{factor.replace('_', ' ')}</span>
                <span className="text-white font-semibold">{score.toFixed(1)}</span>
              </div>
              <div className="mt-1 bg-gray-700 rounded-full h-2">
                <div
                  className="bg-blue-500 h-2 rounded-full"
                  style={{ width: `${score}%` }}
                />
              </div>
            </div>
          ))}
        </div>
      </div>
    )
  }

  const renderDeepfakeDetails = () => {
    if (!details?.deepfake_details) return null

    return (
      <div className="mb-6">
        <h4 className="text-lg font-semibold text-white mb-3">Deepfake Detection</h4>
        <div className="space-y-2 text-sm">
          {details.deepfake_details.frames_analyzed && (
            <div className="flex justify-between">
              <span className="text-gray-400">Frames Analyzed</span>
              <span className="text-white">{details.deepfake_details.frames_analyzed}</span>
            </div>
          )}
          {details.deepfake_details.average_confidence !== undefined && (
            <div className="flex justify-between">
              <span className="text-gray-400">Confidence</span>
              <span className="text-white">{details.deepfake_details.average_confidence.toFixed(1)}%</span>
            </div>
          )}
          {details.deepfake_details.detection_method && (
            <div className="flex justify-between">
              <span className="text-gray-400">Method</span>
              <span className="text-white capitalize">{details.deepfake_details.detection_method.replace('_', ' ')}</span>
            </div>
          )}
        </div>
      </div>
    )
  }

  return (
    <div className="space-y-4 max-h-96 overflow-y-auto">
      {renderDeepfakeDetails()}
      {renderManipulationDetails()}
      {renderViralityDetails()}
      
      {!details?.deepfake_details && !details?.manipulation_details && !details?.virality_details && (
        <p className="text-gray-400 text-center py-8">No additional details available</p>
      )}
    </div>
  )
}

export default DetailsPanel
