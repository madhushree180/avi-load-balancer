import React, { useState } from 'react'
import { Play, Search } from 'lucide-react'

export default function TestForm({ testCases, onRunTests, isRunning }) {
  const [selectedTests, setSelectedTests] = useState([])
  const [searchTerm, setSearchTerm] = useState('')

  const filteredTests = testCases.filter(test =>
    test.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
    (test.description && test.description.toLowerCase().includes(searchTerm.toLowerCase()))
  )

  const handleSelectTest = (testId) => {
    setSelectedTests(prev =>
      prev.includes(testId)
        ? prev.filter(id => id !== testId)
        : [...prev, testId]
    )
  }

  const handleSelectAll = () => {
    if (selectedTests.length === filteredTests.length) {
      setSelectedTests([])
    } else {
      setSelectedTests(filteredTests.map((_, idx) => idx))
    }
  }

  const handleRunTests = () => {
    const testsToRun = selectedTests.map(idx => filteredTests[idx])
    onRunTests(testsToRun)
  }

  return (
    <div className="bg-slate-800 rounded-lg border border-slate-700 p-6">
      <h2 className="text-2xl font-bold mb-6">Select Tests to Run</h2>

      {/* Search Bar */}
      <div className="mb-6">
        <div className="relative">
          <Search className="absolute left-3 top-3 w-5 h-5 text-slate-400" />
          <input
            type="text"
            placeholder="Search test cases..."
            value={searchTerm}
            onChange={e => setSearchTerm(e.target.value)}
            className="w-full bg-slate-700 border border-slate-600 rounded-lg pl-10 pr-4 py-2 text-white placeholder-slate-400 focus:outline-none focus:border-blue-500 focus:ring-1 focus:ring-blue-500"
          />
        </div>
      </div>

      {/* Test List */}
      <div className="mb-6">
        {filteredTests.length === 0 ? (
          <div className="text-center py-8 text-slate-400">
            {testCases.length === 0 ? 'No test cases available' : 'No matching tests found'}
          </div>
        ) : (
          <>
            {/* Select All */}
            <div className="mb-4 pb-4 border-b border-slate-700">
              <label className="flex items-center gap-3 cursor-pointer">
                <input
                  type="checkbox"
                  checked={selectedTests.length === filteredTests.length}
                  onChange={handleSelectAll}
                  className="w-5 h-5 rounded bg-slate-700 border-slate-600 text-blue-500 cursor-pointer"
                />
                <span className="font-medium">
                  Select All {filteredTests.length > 0 && `(${filteredTests.length})`}
                </span>
              </label>
            </div>

            {/* Individual Tests */}
            <div className="space-y-3 max-h-96 overflow-y-auto">
              {filteredTests.map((test, idx) => (
                <TestCheckbox
                  key={idx}
                  test={test}
                  isChecked={selectedTests.includes(idx)}
                  onChange={() => handleSelectTest(idx)}
                />
              ))}
            </div>
          </>
        )}
      </div>

      {/* Run Button */}
      <div className="flex items-center gap-2">
        <button
          onClick={handleRunTests}
          disabled={selectedTests.length === 0 || isRunning}
          className="flex items-center gap-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-cyan-600 hover:from-blue-700 hover:to-cyan-700 rounded-lg font-semibold transition-all disabled:opacity-50 disabled:cursor-not-allowed"
        >
          <Play className="w-5 h-5" />
          Run {selectedTests.length > 0 && `(${selectedTests.length})`} Test{selectedTests.length !== 1 ? 's' : ''}
        </button>
        <span className="text-sm text-slate-400">
          {selectedTests.length === 0 ? 'Select tests to run' : `${selectedTests.length} test${selectedTests.length !== 1 ? 's' : ''} selected`}
        </span>
      </div>
    </div>
  )
}

function TestCheckbox({ test, isChecked, onChange }) {
  return (
    <label className="flex items-start gap-3 p-3 rounded-lg bg-slate-700/50 hover:bg-slate-700 cursor-pointer transition-colors">
      <input
        type="checkbox"
        checked={isChecked}
        onChange={onChange}
        className="w-5 h-5 rounded mt-0.5 bg-slate-700 border-slate-600 text-blue-500 cursor-pointer"
      />
      <div className="flex-1">
        <p className="font-medium">{test.name}</p>
        {test.description && (
          <p className="text-sm text-slate-400 mt-1">{test.description}</p>
        )}
      </div>
    </label>
  )
}
