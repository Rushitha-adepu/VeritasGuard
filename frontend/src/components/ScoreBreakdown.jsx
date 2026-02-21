import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, Legend } from 'recharts'

const ScoreBreakdown = ({ scores, breakdown }) => {
  const data = [
    {
      name: 'Deepfake',
      score: scores.deepfake_confidence || 0,
      contribution: breakdown?.deepfake_contribution || 0,
    },
    {
      name: 'Emotion',
      score: scores.emotional_intensity || 0,
      contribution: breakdown?.emotion_contribution || 0,
    },
    {
      name: 'Manipulation',
      score: scores.manipulation_score || 0,
      contribution: breakdown?.manipulation_contribution || 0,
    },
    {
      name: 'Virality',
      score: scores.virality_risk || 0,
      contribution: breakdown?.virality_contribution || 0,
    },
  ]

  return (
    <div>
      <h3 className="text-2xl font-bold text-white mb-6">Score Breakdown</h3>
      <ResponsiveContainer width="100%" height={300}>
        <BarChart data={data}>
          <CartesianGrid strokeDasharray="3 3" stroke="rgba(255, 255, 255, 0.1)" />
          <XAxis dataKey="name" stroke="#9ca3af" />
          <YAxis stroke="#9ca3af" />
          <Tooltip
            contentStyle={{
              backgroundColor: 'rgba(0, 0, 0, 0.8)',
              border: '1px solid rgba(255, 255, 255, 0.2)',
              borderRadius: '8px',
            }}
            labelStyle={{ color: '#fff' }}
          />
          <Legend />
          <Bar dataKey="score" fill="#3b82f6" name="Component Score" />
          <Bar dataKey="contribution" fill="#8b5cf6" name="PPS Contribution" />
        </BarChart>
      </ResponsiveContainer>

      <div className="mt-6 grid grid-cols-2 gap-4">
        {data.map((item) => (
          <div key={item.name} className="bg-white/5 rounded-lg p-4">
            <div className="text-gray-400 text-sm mb-1">{item.name}</div>
            <div className="text-2xl font-bold text-white">{item.score.toFixed(1)}</div>
            <div className="text-xs text-gray-500 mt-1">
              Contribution: {item.contribution.toFixed(2)} points
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

export default ScoreBreakdown
