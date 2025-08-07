'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { 
  Upload, 
  Users, 
  Video, 
  FileText, 
  CheckCircle, 
  Clock,
  TrendingUp,
  Award,
  BarChart3,
  Settings,
  Home
} from 'lucide-react'
import JobDescriptionForm from '@/components/JobDescriptionForm'
import CVUpload from '@/components/CVUpload'
import CandidateList from '@/components/CandidateList'
import InterviewScheduler from '@/components/InterviewScheduler'
import InterviewRoom from '@/components/InterviewRoom'
import ResultsReport from '@/components/ResultsReport'
import Dashboard from '@/components/Dashboard'
import { Candidate, JobDescription } from '@/lib/api'

export default function MainApp() {
  const [currentStep, setCurrentStep] = useState(0) // 0 = Dashboard, 1+ = Steps
  const [jobData, setJobData] = useState<JobDescription | null>(null)
  const [jobId, setJobId] = useState<number | null>(null)
  const [candidates, setCandidates] = useState<Candidate[]>([])
  const [selectedCandidates, setSelectedCandidates] = useState<Candidate[]>([])
  const [interviewResults, setInterviewResults] = useState<any[]>([])
  const [finalCandidates, setFinalCandidates] = useState<Candidate[]>([])

  const steps = [
    { id: 1, title: 'Job Description', icon: FileText, description: 'Define the role and requirements' },
    { id: 2, title: 'CV Upload', icon: Upload, description: 'Upload candidate CVs (500+)' },
    { id: 3, title: 'AI Screening', icon: Users, description: 'Shortlist top 100 candidates' },
    { id: 4, title: 'Interview Setup', icon: Video, description: 'Schedule Teams interviews' },
    { id: 5, title: 'Virtual Interviews', icon: Video, description: 'Conduct AI-powered interviews' },
    { id: 6, title: 'Final Selection', icon: Award, description: 'Select top candidates' },
    { id: 7, title: 'Report Generation', icon: FileText, description: 'Generate PDF report' },
  ]

  const renderStepContent = () => {
    if (currentStep === 0) {
      return <Dashboard onNavigateToStep={setCurrentStep} />
    }

    switch (currentStep) {
      case 1:
        return <JobDescriptionForm onComplete={(data) => { 
          setJobData(data); 
          setJobId(data.job_id || null);
          setCurrentStep(2) 
        }} />
      case 2:
        return <CVUpload onComplete={(candidates) => { 
          setCandidates(candidates); 
          setCurrentStep(3) 
        }} jobId={jobId || undefined} />
      case 3:
        return <CandidateList candidates={candidates} onSelect={(selected) => { 
          setSelectedCandidates(selected); 
          setCurrentStep(4) 
        }} />
      case 4:
        return <InterviewScheduler candidates={selectedCandidates} onComplete={() => setCurrentStep(5)} jobId={jobId || undefined} />
      case 5:
        return <InterviewRoom candidates={selectedCandidates} onComplete={(results) => { 
          setInterviewResults(results); 
          setCurrentStep(6) 
        }} jobId={jobId || undefined} />
      case 6:
        return <ResultsReport interviewResults={interviewResults} onSelect={(final) => { 
          setFinalCandidates(final); 
          setCurrentStep(7) 
        }} jobData={jobData || undefined} />
      case 7:
        return <ResultsReport finalCandidates={finalCandidates} isFinal={true} jobData={jobData || undefined} />
      default:
        return <JobDescriptionForm onComplete={(data) => { 
          setJobData(data); 
          setJobId(data.job_id || null);
          setCurrentStep(2) 
        }} />
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-gray-50 to-blue-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200 sticky top-0 z-50">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-4">
            <div className="flex items-center space-x-8">
              <div className="flex items-center space-x-4">
                <button
                  onClick={() => setCurrentStep(0)}
                  className={`flex items-center space-x-2 px-4 py-2 rounded-lg transition-colors ${
                    currentStep === 0 
                      ? 'bg-blue-100 text-blue-700' 
                      : 'text-gray-600 hover:bg-gray-100'
                  }`}
                >
                  <Home className="h-5 w-5" />
                  <span className="hidden sm:inline">Dashboard</span>
                </button>
              </div>
              
              {currentStep > 0 && (
                <div className="hidden md:flex items-center space-x-2">
                  <h1 className="text-xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                    AI Interview System
                  </h1>
                </div>
              )}
            </div>
            
            <div className="flex items-center space-x-4">
              {currentStep > 0 && (
                <div className="text-sm text-gray-600">
                  Step {currentStep} of {steps.length}
                </div>
              )}
              {jobId && currentStep > 0 && (
                <div className="text-sm text-blue-600 font-medium">
                  Job ID: {jobId}
                </div>
              )}
            </div>
          </div>
        </div>
      </header>

      {/* Progress Steps - Only show when not on dashboard */}
      {currentStep > 0 && (
        <div className="bg-white border-b border-gray-200">
          <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
            <div className="flex items-center justify-between py-4 overflow-x-auto">
              {steps.map((step, index) => (
                <div key={step.id} className="flex items-center min-w-0">
                  <div className={`flex items-center justify-center w-10 h-10 rounded-full border-2 transition-colors ${
                    currentStep >= step.id 
                      ? 'bg-blue-600 border-blue-600 text-white' 
                      : 'bg-white border-gray-300 text-gray-400'
                  }`}>
                    <step.icon className="w-5 h-5" />
                  </div>
                  <div className="ml-3 min-w-0">
                    <p className={`text-sm font-medium truncate ${
                      currentStep >= step.id ? 'text-blue-600' : 'text-gray-400'
                    }`}>
                      {step.title}
                    </p>
                    <p className="text-xs text-gray-500 truncate">{step.description}</p>
                  </div>
                  {index < steps.length - 1 && (
                    <div className={`w-16 h-0.5 mx-4 ${
                      currentStep > step.id ? 'bg-blue-600' : 'bg-gray-300'
                    }`} />
                  )}
                </div>
              ))}
            </div>
          </div>
        </div>
      )}

      {/* Main Content */}
      <main className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ duration: 0.5 }}
          className="w-full"
        >
          {renderStepContent()}
        </motion.div>
      </main>

      {/* Floating Action Button for Dashboard */}
      {currentStep > 0 && (
        <motion.button
          initial={{ opacity: 0, scale: 0 }}
          animate={{ opacity: 1, scale: 1 }}
          whileHover={{ scale: 1.1 }}
          whileTap={{ scale: 0.9 }}
          onClick={() => setCurrentStep(0)}
          className="fixed bottom-6 right-6 bg-blue-600 text-white p-4 rounded-full shadow-lg hover:bg-blue-700 transition-colors z-50"
        >
          <BarChart3 className="h-6 w-6" />
        </motion.button>
      )}
    </div>
  )
} 