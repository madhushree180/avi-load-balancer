import React, { useState, useEffect } from 'react'
import { Play, Pause, RotateCcw, Download, AlertCircle, CheckCircle, Clock } from 'lucide-react'
import TestForm from './TestForm'
import TestResults from './TestResults'

export default function TestAutomationDashboard() {
  const [testCases, setTestCases] = useState([])
  const [results, setResults] = useState([])
  const [isRunning, setIsRunning] = useState(false)
  const [activeTab, setActiveTab] = useState('tests')
  const [config, setConfig] = useState(null)
  const [progress, setProgress] = useState(0)

  // Fetch test cases on component mount
  useEffect(() => {
    fetchTestCases()
  }, [])

  const fetchTestCases = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/test-cases')
      if (response.ok) {
        const data = await response.json()
        setTestCases(data.test_cases || [])
      }
    } catch (error) {
      console.error('Error fetching test cases:', error)
    }
  }

  const handleRunTests = async (selectedTests) => {
    setIsRunning(true)
    setProgress(0)
    setResults([])

    try {
      const response = await fetch('http://localhost:8000/api/run-tests', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          test_cases: selectedTests,
        }),
      })

      if (response.ok) {
        const data = await response.json()
        setResults(data.results || [])
        setProgress(100)
        setActiveTab('results')
      } else {
        console.error('Error running tests:', response.statusText)
      }
    } catch (error) {
      console.error('Error running tests:', error)
    } finally {
      setIsRunning(false)
    }
  }

  const handlePauseTests = () => {
    setIsRunning(false)
  }

  const handleResetTests = () => {
    setResults([])
    setProgress(0)
    setActiveTab('tests')
  }

  const handleExportResults = () => {
    const dataStr = JSON.stringify(results, null, 2)
    const dataBlob = new Blob([dataStr], { type: 'application/json' })
    const url = URL.createObjectURL(dataBlob)
    const link = document.createElement('a')
    link.href = url
    link.download = `test-results-${new Date().toISOString()}.json`
    link.click()
    URL.revokeObjectURL(url)
  }

  // Calculate statistics
  const stats = {
    total: results.length,
    passed: results.filter(r => r.status === 'PASSED').length,
    failed: results.filter(r => r.status === 'FAILED').length,
    errors: results.filter(r => r.status === 'ERROR').length,
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 to-slate-800 text-white">
      {/* Header */}
      <header className="bg-slate-950 border-b border-slate-700 shadow-lg">
        <div className="max-w-7xl mx-auto px-6 py-6">
          <h1 className="text-4xl font-bold flex items-center gap-3">
            <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-cyan-500 rounded-lg flex items-center justify-center">
              <span className="text-lg font-bold">⚡</span>
            </div>
            Avi Load Balancer Test Framework
          </h1>
          <p className="text-slate-400 mt-2">Automated Test Execution & Monitoring</p>
        </div>
      </header>

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-6 py-8">
        {/* Statistics Cards */}
        {results.length > 0 && (
          <div className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8">
            <StatCard
              label="Total Tests"
              value={stats.total}
              icon={<Clock className="w-6 h-6" />}
              color="blue"
            />
            <StatCard
              label="Passed"
              value={stats.passed}
              icon={<CheckCircle className="w-6 h-6" />}
              color="green"
            />
            <StatCard
              label="Failed"
              value={stats.failed}
              icon={<AlertCircle className="w-6 h-6" />}
              color="red"
            />
            <StatCard
              label="Errors"
              value={stats.errors}
              icon={<AlertCircle className="w-6 h-6" />}
              color="orange"
            />
          </div>
        )}

        {/* Progress Bar */}
        {isRunning && (
          <div className="mb-8">
            <div className="flex justify-between items-center mb-2">
              <span className="text-sm font-medium">Test Execution Progress</span>
              <span className="text-sm font-medium">{progress}%</span>
            </div>
            <div className="w-full bg-slate-700 rounded-full h-2">
              <div
                className="bg-gradient-to-r from-blue-500 to-cyan-500 h-2 rounded-full transition-all duration-300"
                style={{ width: `${progress}%` }}
              />
            </div>
          </div>
        )}

        {/* Control Buttons */}
        <div className="flex gap-3 mb-8 flex-wrap">
          <button
            onClick={() => setActiveTab('tests')}
            disabled={isRunning}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-colors ${
              activeTab === 'tests'
                ? 'bg-blue-600 text-white'
                : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
            } disabled:opacity-50 disabled:cursor-not-allowed`}
          >
            Tests
          </button>
          <button
            onClick={() => setActiveTab('results')}
            disabled={results.length === 0}
            className={`flex items-center gap-2 px-4 py-2 rounded-lg font-medium transition-colors ${
              activeTab === 'results'
                ? 'bg-blue-600 text-white'
                : 'bg-slate-700 text-slate-300 hover:bg-slate-600'
            } disabled:opacity-50 disabled:cursor-not-allowed`}
          >
            Results
          </button>

          {!isRunning && results.length === 0 && (
            <>
              <div className="flex-1" />
            </>
          )}

          {isRunning && (
            <button
              onClick={handlePauseTests}
              className="flex items-center gap-2 px-4 py-2 bg-yellow-600 hover:bg-yellow-700 rounded-lg font-medium transition-colors"
            >
              <Pause className="w-4 h-4" />
              Pause
            </button>
          )}

          {results.length > 0 && (
            <>
              <button
                onClick={handleResetTests}
                className="flex items-center gap-2 px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-lg font-medium transition-colors"
              >
                <RotateCcw className="w-4 h-4" />
                Reset
              </button>
              <button
                onClick={handleExportResults}
                className="flex items-center gap-2 px-4 py-2 bg-slate-700 hover:bg-slate-600 rounded-lg font-medium transition-colors"
              >
                <Download className="w-4 h-4" />
                Export
              </button>
            </>
          )}
        </div>

        {/* Tab Content */}
        {activeTab === 'tests' && (
          <TestForm
            testCases={testCases}
            onRunTests={handleRunTests}
            isRunning={isRunning}
          />
        )}
        {activeTab === 'results' && <TestResults results={results} />}
      </main>
    </div>
  )
}

function StatCard({ label, value, icon, color }) {
  const colorClasses = {
    blue: 'bg-blue-500/10 border-blue-500',
    green: 'bg-green-500/10 border-green-500',
    red: 'bg-red-500/10 border-red-500',
    orange: 'bg-orange-500/10 border-orange-500',
  }

  return (
    <div className={`${colorClasses[color]} border rounded-lg p-4`}>
      <div className="flex items-center justify-between">
        <div>
          <p className="text-sm text-slate-400">{label}</p>
          <p className="text-3xl font-bold mt-2">{value}</p>
        </div>
        <div className={`p-3 rounded-lg bg-${color}-500/20`}>{icon}</div>
      </div>
    </div>
  )
}
