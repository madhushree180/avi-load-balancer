import React, { useState } from 'react'
import { ChevronDown, CheckCircle, XCircle, AlertCircle } from 'lucide-react'

export default function TestResults({ results }) {
  const [expandedResults, setExpandedResults] = useState({})

  const toggleExpanded = (index) => {
    setExpandedResults(prev => ({
      ...prev,
      [index]: !prev[index],
    }))
  }

  if (results.length === 0) {
    return (
      <div className="bg-slate-800 rounded-lg border border-slate-700 p-12 text-center">
        <p className="text-slate-400 text-lg">No test results yet. Run some tests to see results here.</p>
      </div>
    )
  }

  return (
    <div className="bg-slate-800 rounded-lg border border-slate-700 overflow-hidden">
      <div className="p-6 border-b border-slate-700">
        <h2 className="text-2xl font-bold">Test Results</h2>
        <p className="text-slate-400 mt-1">{results.length} test case{results.length !== 1 ? 's' : ''} completed</p>
      </div>

      <div className="divide-y divide-slate-700">
        {results.map((result, index) => (
          <TestResultItem
            key={index}
            result={result}
            isExpanded={expandedResults[index]}
            onToggleExpand={() => toggleExpanded(index)}
          />
        ))}
      </div>
    </div>
  )
}

function TestResultItem({ result, isExpanded, onToggleExpand }) {
  const getStatusIcon = (status) => {
    switch (status) {
      case 'PASSED':
        return <CheckCircle className="w-5 h-5 text-green-500" />
      case 'FAILED':
        return <XCircle className="w-5 h-5 text-red-500" />
      case 'ERROR':
        return <AlertCircle className="w-5 h-5 text-orange-500" />
      default:
        return <AlertCircle className="w-5 h-5 text-slate-500" />
    }
  }

  const getStatusColor = (status) => {
    switch (status) {
      case 'PASSED':
        return 'bg-green-500/10 text-green-400'
      case 'FAILED':
        return 'bg-red-500/10 text-red-400'
      case 'ERROR':
        return 'bg-orange-500/10 text-orange-400'
      default:
        return 'bg-slate-500/10 text-slate-400'
    }
  }

  return (
    <div className="hover:bg-slate-700/50 transition-colors">
      <button
        onClick={onToggleExpand}
        className="w-full p-4 flex items-center gap-4 text-left"
      >
        {/* Status Icon */}
        <div>{getStatusIcon(result.status)}</div>

        {/* Test Name and Status */}
        <div className="flex-1">
          <p className="font-semibold">{result.test_case}</p>
          <span className={`inline-block mt-1 px-2 py-1 rounded text-xs font-medium ${getStatusColor(result.status)}`}>
            {result.status}
          </span>
        </div>

        {/* Expand Icon */}
        <ChevronDown
          className={`w-5 h-5 text-slate-400 transition-transform ${isExpanded ? 'rotate-180' : ''}`}
        />
      </button>

      {/* Expanded Details */}
      {isExpanded && (
        <div className="px-4 pb-4 border-t border-slate-700">
          <div className="bg-slate-700/30 rounded-lg p-4 space-y-3">
            {result.error && (
              <div>
                <p className="text-sm font-medium text-slate-300 mb-1">Error:</p>
                <p className="text-sm text-red-400 font-mono bg-slate-800 p-2 rounded">{result.error}</p>
              </div>
            )}

            {result.execution_time && (
              <div>
                <p className="text-sm font-medium text-slate-300 mb-1">Execution Time:</p>
                <p className="text-sm text-slate-400">{result.execution_time}s</p>
              </div>
            )}

            {result.details && (
              <div>
                <p className="text-sm font-medium text-slate-300 mb-1">Details:</p>
                <pre className="text-xs text-slate-400 bg-slate-800 p-2 rounded overflow-x-auto max-h-40">
                  {typeof result.details === 'string'
                    ? result.details
                    : JSON.stringify(result.details, null, 2)}
                </pre>
              </div>
            )}

            {Object.keys(result).length <= 2 && !result.error && !result.execution_time && !result.details && (
              <p className="text-sm text-slate-400 italic">No additional details available</p>
            )}
          </div>
        </div>
      )}
    </div>
  )
}
