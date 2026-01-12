import React from 'react';
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, RadarChart, PolarGrid, PolarAngleAxis, PolarRadiusAxis, Radar, Legend } from 'recharts';
import { Award, AlertCircle, CheckCircle2, TrendingUp, FileText, Mail, Phone, Linkedin, Github } from 'lucide-react';

function AnalysisResults({ results }) {
  const { resume_data, nlp_analysis, ats_score, suggestions } = results;

  // Prepare data for charts
  const atsBreakdown = Object.entries(ats_score.breakdown).map(([key, value]) => ({
    name: key.replace('_', ' ').toUpperCase(),
    score: Math.round(value)
  }));

  const skillsData = Object.entries(nlp_analysis.skills || {})
    .filter(([_, skills]) => skills.length > 0)
    .map(([category, skills]) => ({
      category: category.charAt(0).toUpperCase() + category.slice(1),
      count: skills.length
    }));

  // Get priority-based suggestions
  const getPriorityIcon = (priority) => {
    switch (priority) {
      case 'high':
        return <AlertCircle className="w-5 h-5 text-red-500" />;
      case 'medium':
        return <TrendingUp className="w-5 h-5 text-yellow-500" />;
      default:
        return <CheckCircle2 className="w-5 h-5 text-blue-500" />;
    }
  };

  const getPriorityColor = (priority) => {
    switch (priority) {
      case 'high':
        return 'border-red-200 bg-red-50';
      case 'medium':
        return 'border-yellow-200 bg-yellow-50';
      default:
        return 'border-blue-200 bg-blue-50';
    }
  };

  return (
    <div className="space-y-8">
      {/* Header with Overall Score */}
      <div className="text-center">
        <h2 className="text-3xl font-bold text-gray-900 mb-4">Resume Analysis Report</h2>
        
        {/* ATS Score Badge */}
        <div className="inline-flex items-center justify-center">
          <div className="relative">
            <div className={`w-32 h-32 rounded-full flex items-center justify-center ${
              ats_score.score >= 80 ? 'bg-green-100' :
              ats_score.score >= 60 ? 'bg-yellow-100' : 'bg-red-100'
            }`}>
              <div className="text-center">
                <div className={`text-4xl font-bold ${
                  ats_score.score >= 80 ? 'text-green-600' :
                  ats_score.score >= 60 ? 'text-yellow-600' : 'text-red-600'
                }`}>
                  {ats_score.score}
                </div>
                <div className="text-sm text-gray-600">ATS Score</div>
              </div>
            </div>
            <div className="absolute -top-2 -right-2">
              <Award className={`w-10 h-10 ${
                ats_score.score >= 80 ? 'text-green-500' :
                ats_score.score >= 60 ? 'text-yellow-500' : 'text-red-500'
              }`} />
            </div>
          </div>
        </div>
        
        <p className="mt-4 text-lg text-gray-600">
          Grade: <span className="font-bold text-gray-900">{ats_score.grade}</span>
        </p>
      </div>

      {/* Contact Information */}
      {resume_data.contact_info && (
        <div className="bg-gray-50 rounded-lg p-6">
          <h3 className="text-xl font-semibold text-gray-900 mb-4 flex items-center">
            <FileText className="w-6 h-6 mr-2 text-indigo-600" />
            Contact Information
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {resume_data.contact_info.email && (
              <div className="flex items-center space-x-2">
                <Mail className="w-5 h-5 text-gray-500" />
                <span className="text-gray-700">{resume_data.contact_info.email}</span>
              </div>
            )}
            {resume_data.contact_info.phone && (
              <div className="flex items-center space-x-2">
                <Phone className="w-5 h-5 text-gray-500" />
                <span className="text-gray-700">{resume_data.contact_info.phone}</span>
              </div>
            )}
            {resume_data.contact_info.linkedin && (
              <div className="flex items-center space-x-2">
                <Linkedin className="w-5 h-5 text-gray-500" />
                <span className="text-gray-700 text-sm">{resume_data.contact_info.linkedin}</span>
              </div>
            )}
            {resume_data.contact_info.github && (
              <div className="flex items-center space-x-2">
                <Github className="w-5 h-5 text-gray-500" />
                <span className="text-gray-700 text-sm">{resume_data.contact_info.github}</span>
              </div>
            )}
          </div>
        </div>
      )}

      {/* ATS Score Breakdown Chart */}
      <div className="bg-white rounded-lg p-6 border border-gray-200">
        <h3 className="text-xl font-semibold text-gray-900 mb-6">ATS Score Breakdown</h3>
        <ResponsiveContainer width="100%" height={300}>
          <BarChart data={atsBreakdown}>
            <CartesianGrid strokeDasharray="3 3" />
            <XAxis dataKey="name" angle={-45} textAnchor="end" height={100} />
            <YAxis domain={[0, 100]} />
            <Tooltip />
            <Bar dataKey="score" fill="#4f46e5" />
          </BarChart>
        </ResponsiveContainer>
      </div>

      {/* Skills Analysis */}
      {skillsData.length > 0 && (
        <div className="bg-white rounded-lg p-6 border border-gray-200">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Skills Distribution</h3>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={skillsData} layout="horizontal">
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis type="number" />
              <YAxis dataKey="category" type="category" width={100} />
              <Tooltip />
              <Bar dataKey="count" fill="#10b981" />
            </BarChart>
          </ResponsiveContainer>
          
          {/* Detailed Skills List */}
          <div className="mt-6 grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
            {Object.entries(nlp_analysis.skills).map(([category, skills]) => (
              skills.length > 0 && (
                <div key={category} className="border border-gray-200 rounded-lg p-4">
                  <h4 className="font-semibold text-gray-900 mb-2 capitalize">{category}</h4>
                  <div className="flex flex-wrap gap-2">
                    {skills.map((skill, idx) => (
                      <span
                        key={idx}
                        className="px-2 py-1 bg-indigo-100 text-indigo-700 text-sm rounded"
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>
              )
            ))}
          </div>
        </div>
      )}

      {/* NLP Analysis Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-6">
        <div className="bg-white rounded-lg p-6 border border-gray-200">
          <h4 className="font-semibold text-gray-900 mb-2">Action Verbs</h4>
          <div className="text-3xl font-bold text-indigo-600 mb-2">
            {nlp_analysis.action_verbs?.count || 0}
          </div>
          <p className="text-sm text-gray-600">
            {nlp_analysis.action_verbs?.diversity || 0} unique verbs used
          </p>
        </div>

        <div className="bg-white rounded-lg p-6 border border-gray-200">
          <h4 className="font-semibold text-gray-900 mb-2">Readability</h4>
          <div className="text-3xl font-bold text-indigo-600 mb-2">
            {nlp_analysis.readability?.score || 0}%
          </div>
          <p className="text-sm text-gray-600">
            Avg {nlp_analysis.readability?.avg_sentence_length || 0} words/sentence
          </p>
        </div>

        <div className="bg-white rounded-lg p-6 border border-gray-200">
          <h4 className="font-semibold text-gray-900 mb-2">Metrics Present</h4>
          <div className="text-3xl font-bold text-indigo-600 mb-2">
            {nlp_analysis.has_metrics ? 'Yes' : 'No'}
          </div>
          <p className="text-sm text-gray-600">
            Quantifiable achievements detected
          </p>
        </div>
      </div>

      {/* Suggestions */}
      {suggestions && suggestions.length > 0 && (
        <div className="bg-white rounded-lg p-6 border border-gray-200">
          <h3 className="text-xl font-semibold text-gray-900 mb-6">Improvement Suggestions</h3>
          <div className="space-y-4">
            {suggestions.map((suggestion, idx) => (
              <div
                key={idx}
                className={`border rounded-lg p-4 ${getPriorityColor(suggestion.priority)}`}
              >
                <div className="flex items-start space-x-3">
                  {getPriorityIcon(suggestion.priority)}
                  <div className="flex-1">
                    <div className="flex items-center justify-between mb-2">
                      <span className="font-semibold text-gray-900">{suggestion.category}</span>
                      <span className={`text-xs font-medium px-2 py-1 rounded ${
                        suggestion.priority === 'high' ? 'bg-red-200 text-red-800' :
                        suggestion.priority === 'medium' ? 'bg-yellow-200 text-yellow-800' :
                        'bg-blue-200 text-blue-800'
                      }`}>
                        {suggestion.priority.toUpperCase()}
                      </span>
                    </div>
                    <p className="text-gray-700">{suggestion.message}</p>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* ATS Recommendations */}
      {ats_score.recommendations && ats_score.recommendations.length > 0 && (
        <div className="bg-indigo-50 rounded-lg p-6 border border-indigo-200">
          <h3 className="text-xl font-semibold text-gray-900 mb-4">ATS Optimization Tips</h3>
          <ul className="space-y-2">
            {ats_score.recommendations.map((rec, idx) => (
              <li key={idx} className="flex items-start space-x-2">
                <CheckCircle2 className="w-5 h-5 text-indigo-600 flex-shrink-0 mt-0.5" />
                <span className="text-gray-700">{rec}</span>
              </li>
            ))}
          </ul>
        </div>
      )}
    </div>
  );
}

export default AnalysisResults;
