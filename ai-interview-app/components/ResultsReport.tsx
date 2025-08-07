'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Award, FileText, Download, CheckCircle, Star, TrendingUp, Users, Mail } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiService, Candidate, JobDescription } from '@/lib/api'

interface ResultsReportProps {
  interviewResults?: any[]
  finalCandidates?: any[]
  isFinal?: boolean
  onSelect?: (finalCandidates: any[]) => void
  jobData?: JobDescription
}

export default function ResultsReport({ 
  interviewResults, 
  finalCandidates, 
  isFinal = false, 
  onSelect,
  jobData
}: ResultsReportProps) {
  const [selectedCandidates, setSelectedCandidates] = useState<any[]>([])
  const [isGeneratingReport, setIsGeneratingReport] = useState(false)

  // Use provided data or simulate results
  const results = interviewResults || finalCandidates || []
  const topCandidates = results
    .sort((a, b) => (b.score || 0) - (a.score || 0))
    .slice(0, 10)
    .map((candidate, index) => ({
      ...candidate,
      uniqueId: candidate.id || `${candidate.name}-${index}` // Ensure unique ID
    }))

  const handleCandidateSelect = (candidate: any) => {
    // Use the unique ID for candidate identification
    const candidateKey = candidate.uniqueId || candidate.id || `${candidate.name}-${candidate.email}`
    
    const isSelected = selectedCandidates.find(c => {
      const cKey = c.uniqueId || c.id || `${c.name}-${c.email}`
      return cKey === candidateKey
    })
    
    if (isSelected) {
      setSelectedCandidates(prev => prev.filter(c => {
        const cKey = c.uniqueId || c.id || `${c.name}-${c.email}`
        return cKey !== candidateKey
      }))
    } else {
      // Allow selection based on available candidates
      let maxCandidates = 3
      if (topCandidates.length === 1) {
        maxCandidates = 1
      } else if (topCandidates.length === 2) {
        maxCandidates = 2
      }
      
      if (selectedCandidates.length < maxCandidates) {
        setSelectedCandidates(prev => [...prev, candidate])
      } else {
        toast.error(`You can only select up to ${maxCandidates} candidate${maxCandidates > 1 ? 's' : ''}`)
      }
    }
  }

  const generatePDFReport = async () => {
    if (!jobData) {
      toast.error('Job data not available for report generation')
      return
    }

    if (!selectedCandidates || selectedCandidates.length === 0) {
      toast.error('No candidates selected for report generation')
      return
    }

    setIsGeneratingReport(true)
    
    try {
      // Generate PDF report using API service
      const pdfBlob = await apiService.generatePDFReport(selectedCandidates, jobData)
      
      // Create download link
      const url = URL.createObjectURL(pdfBlob)
      const a = document.createElement('a')
      a.href = url
      a.download = 'ai-interview-report.pdf'
      document.body.appendChild(a)
      a.click()
      document.body.removeChild(a)
      URL.revokeObjectURL(url)
      
      toast.success('Report generated and downloaded successfully!')
    } catch (error) {
      console.error('Error generating report:', error)
      toast.error('Error generating report. Please try again.')
    } finally {
      setIsGeneratingReport(false)
    }
  }

  const sendPDFReportEmail = async () => {
    if (!jobData) {
      toast.error('Job data not available for email report')
      return
    }

    if (!selectedCandidates || selectedCandidates.length === 0) {
      toast.error('No candidates selected for email report')
      return
    }

    setIsGeneratingReport(true)

    try {
      // Get candidate IDs from selected candidates, using multiple fallback strategies
      const candidateIds = selectedCandidates
        .map((c, index) => {
          // Try multiple ID sources
          let id = c.uniqueId || c.id || c.candidate?.id
          
          // If it's a string that looks like a number, convert it
          if (typeof id === 'string' && !isNaN(parseInt(id))) {
            id = parseInt(id)
          }
          
          // If still no valid ID, use index as fallback
          if (!id || isNaN(id)) {
            id = index + 1 // Use 1-based index as fallback ID
          }
          
          return id
        })
        .filter(id => id !== null && id !== undefined) as number[]
      
      if (candidateIds.length === 0) {
        toast.error('No valid candidate IDs found')
        return
      }
      
      // Get recipient email (use first candidate's email or prompt user)
      const recipientEmail = selectedCandidates[0]?.candidate?.email || selectedCandidates[0]?.email || 'candidate@example.com'
      
      // Send PDF report via email
      const success = await apiService.sendPDFReportEmail(candidateIds, recipientEmail, 1) // Using default job ID
      
      if (success) {
        toast.success('PDF report sent via email successfully!')
      } else {
        toast.error('Failed to send PDF report via email')
      }

    } catch (error) {
      console.error('Error sending email report:', error)
      toast.error('Error sending email report. Please try again.')
    } finally {
      setIsGeneratingReport(false)
    }
  }

  const getScoreColor = (score: number) => {
    if (score >= 90) return 'text-green-600 bg-green-100'
    if (score >= 80) return 'text-blue-600 bg-blue-100'
    if (score >= 70) return 'text-yellow-600 bg-yellow-100'
    return 'text-red-600 bg-red-100'
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-7xl mx-auto"
    >
      <div className="text-center mb-8">
        <div className="flex justify-center mb-4">
          <div className="bg-primary-100 p-3 rounded-full">
            <Award className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <h2 className="text-3xl font-bold text-secondary-900 mb-2">
          {isFinal ? 'Final Results' : 'Candidate Selection'}
        </h2>
        <p className="text-secondary-600">
          {isFinal 
            ? `Top ${finalCandidates?.length || selectedCandidates.length} candidate${(finalCandidates?.length || selectedCandidates.length) > 1 ? 's' : ''} selected with detailed reasoning`
            : topCandidates.length === 1 
              ? 'Review and select the candidate for final consideration'
              : `Select the top ${Math.min(3, topCandidates.length)} candidates for final consideration`
          }
        </p>
      </div>

      {/* Selection Instructions */}
      {!isFinal && (
        <div className="bg-primary-50 rounded-lg p-6 mb-8">
          <div className="flex items-center space-x-3 mb-4">
            <Star className="w-6 h-6 text-primary-600" />
            <h3 className="text-lg font-semibold text-primary-900">
              {topCandidates.length === 1 
                ? 'Select Candidate' 
                : `Select Top ${Math.min(3, topCandidates.length)} Candidates`
              }
            </h3>
          </div>
          <p className="text-primary-700">
            {topCandidates.length === 1 
              ? 'Review the candidate and confirm selection for final consideration.'
              : topCandidates.length === 2
              ? 'Based on the interview results, select 1 or 2 candidates who best match the job requirements. Consider technical skills, communication, problem-solving abilities, and cultural fit.'
              : `Based on the interview results, select the top ${Math.min(3, topCandidates.length)} candidates who best match the job requirements. Consider technical skills, communication, problem-solving abilities, and cultural fit.`
            }
          </p>
        </div>
      )}

      {/* Candidates Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {topCandidates.map((candidate, index) => {
          const candidateData = candidate.candidate || candidate
          const isSelected = selectedCandidates.find(c => {
            const cKey = c.uniqueId || c.id || `${c.name}-${c.email}`
            return cKey === (candidate.uniqueId || candidate.id || candidate.name || `${candidate.name}-${candidate.email}`)
          })
          
          return (
            <motion.div
              key={candidate.id}
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: index * 0.1 }}
              className={`card cursor-pointer transition-all duration-200 ${
                isSelected
                  ? 'ring-2 ring-primary-500 bg-primary-50'
                  : 'hover:shadow-lg'
              }`}
              onClick={() => !isFinal && handleCandidateSelect(candidate)}
            >
              <div className="flex items-start justify-between mb-4">
                <div className="flex-1">
                  <div className="flex items-center space-x-2 mb-2">
                    {index < 3 && (
                      <div className="bg-primary-600 text-white w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold">
                        {index + 1}
                      </div>
                    )}
                    <h3 className="font-semibold text-secondary-900">
                      {candidateData.name}
                    </h3>
                  </div>
                  <p className="text-sm text-secondary-600 mb-2">
                    {candidateData.experience} years experience
                  </p>
                </div>
                
                <div className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(candidate.score)}`}>
                  {candidate.score}%
                </div>
              </div>

              <div className="space-y-3">
                <div className="text-sm text-secondary-600">
                  <strong>Email:</strong> {candidateData.email}
                </div>

                <div className="text-sm text-secondary-600">
                  <strong>Experience:</strong> {candidateData.experience} years
                </div>

                <div>
                  <p className="text-xs font-medium text-secondary-700 mb-1">Skills:</p>
                  <div className="flex flex-wrap gap-1">
                    {(candidateData.skills || []).map((skill: string, skillIndex: number) => (
                      <span
                        key={skillIndex}
                        className="px-2 py-1 bg-secondary-100 text-secondary-700 text-xs rounded"
                      >
                        {skill}
                      </span>
                    ))}
                  </div>
                </div>

                {candidate.feedback && (
                  <div className="text-sm text-secondary-600">
                    <strong>Feedback:</strong> {candidate.feedback}
                  </div>
                )}

                {candidate.duration && (
                  <div className="text-sm text-secondary-600">
                    <strong>Interview Duration:</strong> {candidate.duration} minutes
                  </div>
                )}
              </div>

              {isSelected && (
                <div className="absolute top-2 right-2">
                  <CheckCircle className="w-6 h-6 text-primary-600" />
                </div>
              )}
            </motion.div>
          )
        })}
      </div>

      {/* Selection Summary */}
      {selectedCandidates.length > 0 && !isFinal && (
        <div className="bg-white rounded-lg border border-secondary-200 p-6 mb-8">
          <h3 className="text-lg font-semibold text-secondary-900 mb-4">
            Selected Candidates ({selectedCandidates.length}/{topCandidates.length === 1 ? 1 : topCandidates.length === 2 ? 2 : 3})
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {selectedCandidates.map((candidate, index) => {
              const candidateData = candidate.candidate || candidate
              return (
                <div key={candidate.id} className="bg-primary-50 rounded-lg p-4">
                  <div className="flex items-center space-x-2 mb-2">
                    <div className="bg-primary-600 text-white w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold">
                      {index + 1}
                    </div>
                    <h4 className="font-semibold text-secondary-900">
                      {candidateData.name}
                    </h4>
                  </div>
                  <p className="text-sm text-secondary-600">
                    Score: {candidate.score}%
                  </p>
                </div>
              )
            })}
          </div>
        </div>
      )}

      {/* Action Buttons */}
      {!isFinal && (
        <div className="flex justify-center mb-8">
          {topCandidates.length === 1 ? (
            // Single candidate - allow selection with just 1
            selectedCandidates.length === 1 && (
              <button
                onClick={() => onSelect?.(selectedCandidates)}
                className="btn-primary flex items-center space-x-2"
              >
                <Award className="w-5 h-5" />
                <span>Confirm Selection</span>
              </button>
            )
          ) : topCandidates.length === 2 ? (
            // Two candidates - allow selection with 1 or 2
            selectedCandidates.length >= 1 && (
              <button
                onClick={() => onSelect?.(selectedCandidates)}
                className="btn-primary flex items-center space-x-2"
              >
                <Award className="w-5 h-5" />
                <span>Confirm Selection ({selectedCandidates.length}/{topCandidates.length})</span>
              </button>
            )
          ) : (
            // Multiple candidates - require 3 selections
            selectedCandidates.length === 3 && (
              <button
                onClick={() => onSelect?.(selectedCandidates)}
                className="btn-primary flex items-center space-x-2"
              >
                <Award className="w-5 h-5" />
                <span>Confirm Top 3 Selection</span>
              </button>
            )
          )}
        </div>
      )}

      {/* Generate Report */}
      {isFinal && (
        <div className="text-center space-y-4">
          <div className="flex justify-center space-x-4">
            <button
              onClick={generatePDFReport}
              disabled={isGeneratingReport || !jobData}
              className="btn-primary flex items-center space-x-2"
            >
              {isGeneratingReport ? (
                <>
                  <div className="loading-spinner" />
                  <span>Generating Report...</span>
                </>
              ) : (
                <>
                  <Download className="w-5 h-5" />
                  <span>Download PDF Report</span>
                </>
              )}
            </button>
            
            <button
              onClick={sendPDFReportEmail}
              disabled={isGeneratingReport || !jobData}
              className="btn-secondary flex items-center space-x-2"
            >
              {isGeneratingReport ? (
                <>
                  <div className="loading-spinner" />
                  <span>Sending Email...</span>
                </>
              ) : (
                <>
                  <Mail className="w-5 h-5" />
                  <span>Email PDF Report</span>
                </>
              )}
            </button>
          </div>
        </div>
      )}

      {/* Statistics */}
      <div className="mt-8 bg-white rounded-lg border border-secondary-200 p-6">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
          <div className="text-center">
            <div className="text-2xl font-bold text-primary-600">
              {results.length}
            </div>
            <div className="text-sm text-secondary-600">Total Candidates</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-green-600">
              {results.filter(r => (r.score || 0) >= 80).length}
            </div>
            <div className="text-sm text-secondary-600">High Score (80%+)</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-blue-600">
              {Math.round(results.reduce((acc, r) => acc + (r.score || 0), 0) / results.length)}
            </div>
            <div className="text-sm text-secondary-600">Average Score</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-purple-600">
              {selectedCandidates.length}
            </div>
            <div className="text-sm text-secondary-600">Selected</div>
          </div>
        </div>
      </div>

      {/* Final Report Preview */}
      {isFinal && finalCandidates && (
        <div className="mt-8 bg-white rounded-lg border border-secondary-200 p-6">
          <h3 className="text-lg font-semibold text-secondary-900 mb-4">
            Final Selection Report
          </h3>
          <div className="space-y-4">
            {finalCandidates.map((candidate, index) => {
              const candidateData = candidate.candidate || candidate
              return (
                <div key={candidate.id} className="border-l-4 border-primary-500 pl-4">
                  <div className="flex items-center space-x-2 mb-2">
                    <div className="bg-primary-600 text-white w-6 h-6 rounded-full flex items-center justify-center text-xs font-bold">
                      {index + 1}
                    </div>
                    <h4 className="font-semibold text-secondary-900">
                      {candidateData.name}
                    </h4>
                    <span className="text-sm text-secondary-600">
                      Score: {candidate.score}%
                    </span>
                  </div>
                  <p className="text-sm text-secondary-600">
                    <strong>Reasoning:</strong> {candidate.feedback || 'Strong technical background with excellent communication skills and cultural fit.'}
                  </p>
                </div>
              )
            })}
          </div>
        </div>
      )}
    </motion.div>
  )
} 