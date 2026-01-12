import React, { useState } from 'react';
import FileUpload from './components/FileUpload';
import AnalysisResults from './components/AnalysisResults';
import JobMatcher from './components/JobMatcher';
import { FileText, Target, TrendingUp } from 'lucide-react';
import './App.css';

function App() {
  const [analysisResults, setAnalysisResults] = useState(null);
  const [loading, setLoading] = useState(false);
  const [activeTab, setActiveTab] = useState('upload');

  const handleAnalysisComplete = (results) => {
    setAnalysisResults(results);
    setActiveTab('results');
  };

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100">
      {/* Header */}
      <header className="bg-white shadow-md">
        <div className="max-w-7xl mx-auto px-4 py-6 sm:px-6 lg:px-8">
          <div className="flex items-center justify-between">
            <div className="flex items-center space-x-3">
              <FileText className="w-8 h-8 text-indigo-600" />
              <h1 className="text-3xl font-bold text-gray-900">
                AI Resume Analyzer
              </h1>
            </div>
            <div className="flex items-center space-x-2 text-sm text-gray-600">
              <TrendingUp className="w-5 h-5" />
              <span>Powered by NLP & Machine Learning</span>
            </div>
          </div>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 py-8 sm:px-6 lg:px-8">
        {/* Tab Navigation */}
        <div className="bg-white rounded-lg shadow-md mb-6">
          <nav className="flex border-b border-gray-200">
            <button
              onClick={() => setActiveTab('upload')}
              className={`flex-1 px-6 py-4 text-center font-medium transition-colors ${
                activeTab === 'upload'
                  ? 'text-indigo-600 border-b-2 border-indigo-600'
                  : 'text-gray-600 hover:text-gray-900'
              }`}
            >
              <FileText className="w-5 h-5 inline-block mr-2" />
              Upload Resume
            </button>
            <button
              onClick={() => setActiveTab('results')}
              disabled={!analysisResults}
              className={`flex-1 px-6 py-4 text-center font-medium transition-colors ${
                activeTab === 'results'
                  ? 'text-indigo-600 border-b-2 border-indigo-600'
                  : 'text-gray-600 hover:text-gray-900'
              } ${!analysisResults ? 'opacity-50 cursor-not-allowed' : ''}`}
            >
              <TrendingUp className="w-5 h-5 inline-block mr-2" />
              Analysis Results
            </button>
            <button
              onClick={() => setActiveTab('matcher')}
              disabled={!analysisResults}
              className={`flex-1 px-6 py-4 text-center font-medium transition-colors ${
                activeTab === 'matcher'
                  ? 'text-indigo-600 border-b-2 border-indigo-600'
                  : 'text-gray-600 hover:text-gray-900'
              } ${!analysisResults ? 'opacity-50 cursor-not-allowed' : ''}`}
            >
              <Target className="w-5 h-5 inline-block mr-2" />
              Job Matcher
            </button>
          </nav>
        </div>

        {/* Tab Content */}
        <div className="bg-white rounded-lg shadow-md p-6">
          {activeTab === 'upload' && (
            <FileUpload
              onAnalysisComplete={handleAnalysisComplete}
              setLoading={setLoading}
              loading={loading}
            />
          )}

          {activeTab === 'results' && analysisResults && (
            <AnalysisResults results={analysisResults} />
          )}

          {activeTab === 'matcher' && analysisResults && (
            <JobMatcher resumeData={analysisResults} />
          )}
        </div>

        {/* Features Section */}
        <div className="mt-12 grid grid-cols-1 md:grid-cols-3 gap-6">
          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center mb-4">
              <div className="w-12 h-12 bg-indigo-100 rounded-full flex items-center justify-center">
                <FileText className="w-6 h-6 text-indigo-600" />
              </div>
            </div>
            <h3 className="text-lg font-semibold mb-2">Smart Parsing</h3>
            <p className="text-gray-600">
              Extract structured data from PDF, DOCX, and TXT resumes using advanced NLP techniques.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center mb-4">
              <div className="w-12 h-12 bg-green-100 rounded-full flex items-center justify-center">
                <TrendingUp className="w-6 h-6 text-green-600" />
              </div>
            </div>
            <h3 className="text-lg font-semibold mb-2">ATS Scoring</h3>
            <p className="text-gray-600">
              Get detailed ATS compatibility scores and recommendations to optimize your resume.
            </p>
          </div>

          <div className="bg-white rounded-lg shadow-md p-6">
            <div className="flex items-center mb-4">
              <div className="w-12 h-12 bg-purple-100 rounded-full flex items-center justify-center">
                <Target className="w-6 h-6 text-purple-600" />
              </div>
            </div>
            <h3 className="text-lg font-semibold mb-2">Job Matching</h3>
            <p className="text-gray-600">
              Compare your resume against job descriptions to identify gaps and opportunities.
            </p>
          </div>
        </div>
      </main>

      {/* Footer */}
      <footer className="mt-12 py-6 text-center text-gray-600">
        <p>© 2024 AI Resume Analyzer. Built with React & Flask.</p>
      </footer>
    </div>
  );
}

export default App;
