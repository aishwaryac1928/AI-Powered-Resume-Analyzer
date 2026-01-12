import React, { useState } from 'react';
import { Target, TrendingUp, AlertCircle, CheckCircle2, XCircle } from 'lucide-react';
import axios from 'axios';

const API_URL = 'http://localhost:5000/api';

function JobMatcher({ resumeData }) {
  const [jobDescription, setJobDescription] = useState('');
  const [matchResults, setMatchResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState(null);

  const handleMatch = async () => {
    if (!jobDescription.trim()) {
      setError('Please enter a job description');
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const response = await axios.post(`${API_URL}/match-job`, {
        resume_text: resumeData.resume_data.raw_text,
        job_description: jobDescription
      });

      if (response.data.success) {
        setMatchResults(response.data.match_score);
      } else {
        setError(response.data.error || 'Matching failed');
      }
    } catch (err) {
      setError('Failed to match job description. Please try again.');
      console.error('Match error:', err);
    } finally {
      setLoading(false);
    }
  };

  const getMatchColor = (score) => {
    if (score >= 80) return 'text-green-600 bg-green-100';
    if (score >= 70) return 'text-blue-600 bg-blue-100';
    if (score >= 60) return 'text-yellow-600 bg-yellow-100';
    return 'text-red-600 bg-red-100';
  };

  const getMatchIcon = (level) => {
    if (level === 'Excellent Match' || level === 'Good Match') {
      return <CheckCircle2 className="w-6 h-6 text-green-500" />;
    } else if (level === 'Fair Match' || level === 'Moderate Match') {
      return <AlertCircle className="w-6 h-6 text-yellow-500" />;
    }
    return <XCircle className="w-6 h-6 text-red-500" />;
  };

  return (
    <div className="max-w-4xl mx-auto space-y-6">
      <div className="text-center mb-8">
        <h2 className="text-2xl font-bold text-gray-900 mb-2">
          Job Description Matcher
        </h2>
        <p className="text-gray-600">
          Compare your resume against a specific job description to see how well you match
        </p>
      </div>

      {/* Job Description Input */}
      <div className="bg-white rounded-lg p-6 border border-gray-200">
        <label className="block text-sm font-medium text-gray-700 mb-2">
          Job Description
        </label>
        <textarea
          value={jobDescription}
          onChange={(e) => setJobDescription(e.target.value)}
          placeholder="Paste the job description here..."
          className="w-full h-48 px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-indigo-500 focus:border-transparent resize-none"
        />
        
        <button
          onClick={handleMatch}
          disabled={loading || !jobDescription.trim()}
          className={`mt-4 px-6 py-3 rounded-lg font-medium text-white transition-colors flex items-center space-x-2 ${
            loading || !jobDescription.trim()
              ? 'bg-gray-400 cursor-not-allowed'
              : 'bg-indigo-600 hover:bg-indigo-700'
          }`}
        >
          {loading ? (
            <>
              <TrendingUp className="w-5 h-5 animate-pulse" />
              <span>Analyzing Match...</span>
            </>
          ) : (
            <>
              <Target className="w-5 h-5" />
              <span>Calculate Match Score</span>
            </>
          )}
        </button>
      </div>

      {/* Error Message */}
      {error && (
        <div className="p-4 bg-red-50 border border-red-200 rounded-lg flex items-start">
          <XCircle className="w-5 h-5 text-red-600 mr-3 flex-shrink-0 mt-0.5" />
          <div>
            <p className="text-sm font-medium text-red-800">Error</p>
            <p className="text-sm text-red-600 mt-1">{error}</p>
          </div>
        </div>
      )}

      {/* Match Results */}
      {matchResults && (
        <div className="space-y-6 animate-fadeIn">
          {/* Overall Match Score */}
          <div className="bg-white rounded-lg p-8 border border-gray-200 text-center">
            <div className="flex items-center justify-center mb-4">
              {getMatchIcon(matchResults.level)}
            </div>
            <h3 className="text-2xl font-bold text-gray-900 mb-2">
              {matchResults.level}
            </h3>
            <div className={`inline-block px-6 py-3 rounded-full text-3xl font-bold ${getMatchColor(matchResults.score)}`}>
              {matchResults.score}%
            </div>
            <p className="text-gray-600 mt-4">
              Your resume matches this job description
            </p>
          </div>

          {/* Match Insights */}
          <div className="grid grid-cols-1 md:grid-cols-2 gap-6">
            <div className="bg-white rounded-lg p-6 border border-gray-200">
              <h4 className="font-semibold text-gray-900 mb-4 flex items-center">
                <CheckCircle2 className="w-5 h-5 mr-2 text-green-600" />
                What's Working
              </h4>
              <ul className="space-y-2 text-sm text-gray-700">
                {matchResults.score >= 80 && (
                  <>
                    <li>• Strong keyword alignment</li>
                    <li>• Excellent skill match</li>
                    <li>• Well-structured resume</li>
                  </>
                )}
                {matchResults.score >= 60 && matchResults.score < 80 && (
                  <>
                    <li>• Good baseline match</li>
                    <li>• Core skills present</li>
                    <li>• Relevant experience shown</li>
                  </>
                )}
                {matchResults.score < 60 && (
                  <>
                    <li>• Some relevant experience</li>
                    <li>• Basic qualifications met</li>
                  </>
                )}
              </ul>
            </div>

            <div className="bg-white rounded-lg p-6 border border-gray-200">
              <h4 className="font-semibold text-gray-900 mb-4 flex items-center">
                <AlertCircle className="w-5 h-5 mr-2 text-yellow-600" />
                Areas to Improve
              </h4>
              <ul className="space-y-2 text-sm text-gray-700">
                {matchResults.score < 80 && (
                  <>
                    <li>• Add more relevant keywords from the job description</li>
                    <li>• Highlight specific skills mentioned in the posting</li>
                  </>
                )}
                {matchResults.score < 70 && (
                  <>
                    <li>• Quantify your achievements with metrics</li>
                    <li>• Align experience descriptions with job requirements</li>
                  </>
                )}
                {matchResults.score < 60 && (
                  <>
                    <li>• Emphasize transferable skills</li>
                    <li>• Consider restructuring to highlight relevant experience</li>
                  </>
                )}
              </ul>
            </div>
          </div>

          {/* Recommendations */}
          <div className="bg-indigo-50 rounded-lg p-6 border border-indigo-200">
            <h4 className="font-semibold text-gray-900 mb-4">Recommendations</h4>
            <div className="space-y-3">
              {matchResults.score < 70 && (
                <div className="flex items-start space-x-2">
                  <div className="w-2 h-2 bg-indigo-600 rounded-full mt-2 flex-shrink-0"></div>
                  <p className="text-gray-700">
                    Review the job description carefully and incorporate key terms naturally throughout your resume
                  </p>
                </div>
              )}
              <div className="flex items-start space-x-2">
                <div className="w-2 h-2 bg-indigo-600 rounded-full mt-2 flex-shrink-0"></div>
                <p className="text-gray-700">
                  Tailor your professional summary to directly address the job requirements
                </p>
              </div>
              <div className="flex items-start space-x-2">
                <div className="w-2 h-2 bg-indigo-600 rounded-full mt-2 flex-shrink-0"></div>
                <p className="text-gray-700">
                  Use action verbs and quantifiable results that align with the role's expectations
                </p>
              </div>
              {matchResults.score >= 70 && (
                <div className="flex items-start space-x-2">
                  <div className="w-2 h-2 bg-indigo-600 rounded-full mt-2 flex-shrink-0"></div>
                  <p className="text-gray-700">
                    Your resume is well-aligned! Consider highlighting 2-3 specific achievements that directly relate to this role
                  </p>
                </div>
              )}
            </div>
          </div>
        </div>
      )}

      {/* Info Section */}
      {!matchResults && (
        <div className="bg-gray-50 rounded-lg p-6">
          <h3 className="font-semibold text-gray-900 mb-3">How Job Matching Works</h3>
          <ul className="space-y-2 text-sm text-gray-700">
            <li className="flex items-start">
              <span className="mr-2">•</span>
              <span>We analyze keyword overlap between your resume and the job description</span>
            </li>
            <li className="flex items-start">
              <span className="mr-2">•</span>
              <span>Skills are compared to identify matches and gaps</span>
            </li>
            <li className="flex items-start">
              <span className="mr-2">•</span>
              <span>Experience level and requirements are evaluated</span>
            </li>
            <li className="flex items-start">
              <span className="mr-2">•</span>
              <span>A comprehensive match score helps you understand your fit for the role</span>
            </li>
          </ul>
        </div>
      )}
    </div>
  );
}

export default JobMatcher;
