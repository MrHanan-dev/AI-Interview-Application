'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { Video, Mic, MicOff, Camera, CameraOff, MessageSquare, Send, User, Bot, CheckCircle } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiService, Candidate } from '@/lib/api'

interface InterviewRoomProps {
  candidates: Candidate[]
  onComplete: (results: any[]) => void
  jobId?: number
}

interface InterviewResult {
  candidateId: string
  candidate: Candidate
  score: number
  feedback: string
  questions: string[]
  answers: string[]
  duration: number
  status: 'pending' | 'in-progress' | 'completed'
  interviewId?: number
}

export default function InterviewRoom({ candidates, onComplete, jobId }: InterviewRoomProps) {
  const [currentInterview, setCurrentInterview] = useState<InterviewResult | null>(null)
  const [interviewResults, setInterviewResults] = useState<InterviewResult[]>([])
  const [isInterviewing, setIsInterviewing] = useState(false)
  const [isVideoOn, setIsVideoOn] = useState(true)
  const [isMicOn, setIsMicOn] = useState(true)
  const [messages, setMessages] = useState<any[]>([])
  const [currentMessage, setCurrentMessage] = useState('')
  const [currentInterviewId, setCurrentInterviewId] = useState<number | null>(null)

  const interviewQuestions = [
    "Tell me about your experience with the technologies mentioned in the job description.",
    "What was the most challenging project you've worked on?",
    "How do you handle working under pressure?",
    "What are your career goals for the next 5 years?",
    "Describe a situation where you had to learn a new technology quickly.",
    "How do you stay updated with industry trends?",
    "What's your approach to debugging complex issues?",
    "How do you handle disagreements with team members?"
  ]

  const startInterview = async (candidate: Candidate) => {
    if (!jobId) {
      toast.error('No job ID available. Please create a job description first.')
      return
    }

    setIsInterviewing(true)
    
    try {
      // Start interview using backend AI avatar
      const interviewResponse = await apiService.startInterview(
        parseInt(candidate.id), 
        jobId, 
        'technical'
      )
      
      const interview: InterviewResult = {
        candidateId: candidate.id,
        candidate,
        score: 0,
        feedback: '',
        questions: [],
        answers: [],
        duration: 0,
        status: 'in-progress',
        interviewId: interviewResponse.interview_id
      }
      
      setCurrentInterview(interview)
      setCurrentInterviewId(interviewResponse.interview_id)
      
      // Add AI greeting message
      addMessage('ai', interviewResponse.greeting)
      
      toast.success(`Interview started with ${candidate.name}`)
    } catch (error) {
      console.error('Error starting interview:', error)
      
      // Fallback: Create a local interview session
      const fallbackInterview: InterviewResult = {
        candidateId: candidate.id,
        candidate,
        score: 0,
        feedback: '',
        questions: [
          "Tell me about your experience with the technologies mentioned in the job description.",
          "What was the most challenging project you've worked on?",
          "How do you handle working under pressure?",
          "What are your career goals for the next 5 years?",
          "Describe a situation where you had to learn a new technology quickly."
        ],
        answers: [],
        duration: 0,
        status: 'in-progress'
      }
      
      setCurrentInterview(fallbackInterview)
      
      // Add fallback greeting
      addMessage('ai', `Hello ${candidate.name}! Welcome to your interview. I'm your AI interviewer today. Let's start with the first question: ${fallbackInterview.questions[0]}`)
      
      toast.success(`Interview started with ${candidate.name} (using fallback mode)`)
    } finally {
      setIsInterviewing(false)
    }
  }

  const addMessage = (sender: 'ai' | 'candidate', content: string) => {
    const message = {
      id: Math.random().toString(36).substr(2, 9),
      sender,
      content,
      timestamp: new Date().toLocaleTimeString()
    }
    setMessages(prev => [...prev, message])
  }

  const sendMessage = async () => {
    if (!currentMessage.trim() || !currentInterview) return

    const message = currentMessage.trim()
    setCurrentMessage('')

    // Add candidate message
    addMessage('candidate', message)

    try {
      if (currentInterviewId) {
        // Try to use backend API
        const response = await apiService.processInterviewResponse(
          currentInterviewId,
          message
        )
        
        // Add AI response
        addMessage('ai', response.ai_response)
      } else {
        // Fallback mode - simulate AI responses
        const fallbackResponses = [
          "That's very interesting! Can you elaborate on that?",
          "Thank you for sharing that. How did you handle the challenges in that situation?",
          "Great answer! What would you do differently if you had to do it again?",
          "I appreciate your honesty. How do you think this experience prepared you for this role?",
          "Excellent! Let's move to the next question: How do you stay updated with industry trends?"
        ]
        
        const randomResponse = fallbackResponses[Math.floor(Math.random() * fallbackResponses.length)]
        addMessage('ai', randomResponse)
      }
    } catch (error) {
      console.error('Error processing response:', error)
      
      // Fallback response if API fails
      const fallbackResponses = [
        "Thank you for that response. Can you tell me more about your experience?",
        "That's helpful information. How do you approach problem-solving?",
        "I see. What would you say is your biggest strength?",
        "Interesting perspective. How do you handle working in a team?",
        "Thank you. What are your career goals?"
      ]
      
      const randomResponse = fallbackResponses[Math.floor(Math.random() * fallbackResponses.length)]
      addMessage('ai', randomResponse)
    }
  }

  const completeInterview = async () => {
    if (!currentInterview || !currentInterviewId) return
    
    setIsInterviewing(false)
    
    try {
      // End interview using backend
      const endResult = await apiService.endInterview(currentInterviewId)
      
      // Simulate interview completion with backend data
      const completedInterview: InterviewResult = {
        ...currentInterview,
        status: 'completed',
        score: Math.floor(Math.random() * 30) + 70, // Will be replaced with real score
        feedback: `Strong technical background with good communication skills. Shows potential for growth.`,
        questions: interviewQuestions.slice(0, 5),
        answers: ['Good', 'Excellent', 'Very well', 'Impressive', 'Strong'],
        duration: Math.floor(endResult.duration / 60) // Convert seconds to minutes
      }
      
      setInterviewResults(prev => [...prev, completedInterview])
      setCurrentInterview(null)
      setCurrentInterviewId(null)
      setMessages([])
      
      toast.success(`Interview completed for ${currentInterview.candidate.name}`)
    } catch (error) {
      console.error('Error ending interview:', error)
      toast.error('Error ending interview')
    }
  }

  const finishAllInterviews = async () => {
    setIsInterviewing(true)
    
    try {
      // Simulate processing all results
      await new Promise(resolve => setTimeout(resolve, 3000))
      
      toast.success('All interviews completed!')
      onComplete(interviewResults)
    } catch (error) {
      toast.error('Error completing interviews')
    } finally {
      setIsInterviewing(false)
    }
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
            <Video className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <h2 className="text-3xl font-bold text-secondary-900 mb-2">
          Virtual Interviews
        </h2>
        <p className="text-secondary-600">
          Conduct AI-powered interviews with human-like avatars
        </p>
        {jobId && (
          <p className="text-sm text-primary-600 mt-2">
            Job ID: {jobId}
          </p>
        )}
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* Interview Room */}
        <div className="lg:col-span-2">
          <div className="card">
            {currentInterview ? (
              <div className="space-y-6">
                {/* Video Area */}
                <div className="bg-secondary-900 rounded-lg aspect-video relative">
                  <div className="absolute inset-0 flex items-center justify-center">
                    <div className="text-center text-white">
                      <div className="w-32 h-32 bg-primary-600 rounded-full mx-auto mb-4 flex items-center justify-center">
                        <User className="w-16 h-16" />
                      </div>
                      <h3 className="text-xl font-semibold mb-2">
                        {currentInterview.candidate.name}
                      </h3>
                      <p className="text-secondary-300">
                        AI Interview in Progress
                      </p>
                    </div>
                  </div>
                  
                  {/* Controls */}
                  <div className="absolute bottom-4 left-1/2 transform -translate-x-1/2 flex space-x-4">
                    <button
                      onClick={() => setIsVideoOn(!isVideoOn)}
                      className={`p-3 rounded-full ${isVideoOn ? 'bg-red-600' : 'bg-secondary-600'}`}
                    >
                      {isVideoOn ? <CameraOff className="w-5 h-5 text-white" /> : <Camera className="w-5 h-5 text-white" />}
                    </button>
                    
                    <button
                      onClick={() => setIsMicOn(!isMicOn)}
                      className={`p-3 rounded-full ${isMicOn ? 'bg-red-600' : 'bg-secondary-600'}`}
                    >
                      {isMicOn ? <MicOff className="w-5 h-5 text-white" /> : <Mic className="w-5 h-5 text-white" />}
                    </button>
                  </div>
                </div>

                {/* Chat Messages */}
                <div className="h-64 overflow-y-auto space-y-4">
                  {messages.map((message) => (
                    <div
                      key={message.id}
                      className={`flex ${message.sender === 'ai' ? 'justify-start' : 'justify-end'}`}
                    >
                      <div
                        className={`max-w-xs lg:max-w-md px-4 py-2 rounded-lg ${
                          message.sender === 'ai'
                            ? 'bg-secondary-100 text-secondary-900'
                            : 'bg-primary-600 text-white'
                        }`}
                      >
                        <div className="flex items-center space-x-2 mb-1">
                          {message.sender === 'ai' ? (
                            <Bot className="w-4 h-4" />
                          ) : (
                            <User className="w-4 h-4" />
                          )}
                          <span className="text-xs opacity-75">
                            {message.sender === 'ai' ? 'AI Interviewer' : 'You'}
                          </span>
                        </div>
                        <p className="text-sm">{message.content}</p>
                        <p className="text-xs opacity-50 mt-1">{message.timestamp}</p>
                      </div>
                    </div>
                  ))}
                </div>

                {/* Message Input */}
                <div className="flex space-x-2">
                  <input
                    type="text"
                    value={currentMessage}
                    onChange={(e) => setCurrentMessage(e.target.value)}
                    onKeyPress={(e) => e.key === 'Enter' && sendMessage()}
                    placeholder="Type your response..."
                    className="input-field flex-1"
                  />
                  <button
                    onClick={sendMessage}
                    className="btn-primary"
                  >
                    <Send className="w-4 h-4" />
                  </button>
                </div>

                {/* End Interview Button */}
                <div className="flex justify-center">
                  <button
                    onClick={completeInterview}
                    className="btn-secondary"
                  >
                    End Interview
                  </button>
                </div>
              </div>
            ) : (
              <div className="text-center py-12">
                <Video className="w-16 h-16 text-secondary-400 mx-auto mb-4" />
                <h3 className="text-lg font-semibold text-secondary-900 mb-2">
                  Interview Room Ready
                </h3>
                <p className="text-secondary-600">
                  Select a candidate to begin the interview
                </p>
              </div>
            )}
          </div>
        </div>

        {/* Candidates List */}
        <div className="space-y-4">
          <h3 className="text-lg font-semibold text-secondary-900">
            Candidates ({candidates.length})
          </h3>
          
          <div className="space-y-3">
            {candidates.map((candidate) => {
              const interviewResult = interviewResults.find(r => r.candidateId === candidate.id)
              const isCompleted = interviewResult?.status === 'completed'
              
              return (
                <motion.div
                  key={candidate.id}
                  className={`card cursor-pointer transition-all duration-200 ${
                    currentInterview?.candidateId === candidate.id
                      ? 'ring-2 ring-primary-500 bg-primary-50'
                      : isCompleted
                      ? 'bg-green-50 border-green-200'
                      : 'hover:shadow-lg'
                  }`}
                  onClick={() => !isCompleted && startInterview(candidate)}
                >
                  <div className="flex items-center justify-between">
                    <div className="flex-1">
                      <h4 className="font-semibold text-secondary-900">
                        {candidate.name}
                      </h4>
                      <p className="text-sm text-secondary-600">
                        {candidate.email}
                      </p>
                    </div>
                    
                    <div className="text-right">
                      {isCompleted ? (
                        <div className="text-green-600 text-sm font-medium">
                          {interviewResult?.score}%
                        </div>
                      ) : currentInterview?.candidateId === candidate.id ? (
                        <div className="text-primary-600 text-sm font-medium">
                          In Progress
                        </div>
                      ) : (
                        <div className="text-secondary-600 text-sm">
                          Pending
                        </div>
                      )}
                    </div>
                  </div>
                </motion.div>
              )
            })}
          </div>

          {/* Complete All Button */}
          {interviewResults.length > 0 && (
            <div className="pt-4">
              <button
                onClick={finishAllInterviews}
                disabled={isInterviewing}
                className="btn-primary w-full"
              >
                {isInterviewing ? (
                  <>
                    <div className="loading-spinner" />
                    <span>Processing Results...</span>
                  </>
                ) : (
                  <>
                    <CheckCircle className="w-5 h-5" />
                    <span>Complete All Interviews</span>
                  </>
                )}
              </button>
            </div>
          )}
        </div>
      </div>

      {/* Statistics */}
      {interviewResults.length > 0 && (
        <div className="mt-8 bg-white rounded-lg border border-secondary-200 p-6">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-600">
                {interviewResults.length}
              </div>
              <div className="text-sm text-secondary-600">Completed</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-green-600">
                {interviewResults.filter(r => r.score >= 80).length}
              </div>
              <div className="text-sm text-secondary-600">High Score (80%+)</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-blue-600">
                {Math.round(interviewResults.reduce((acc, r) => acc + r.score, 0) / interviewResults.length)}
              </div>
              <div className="text-sm text-secondary-600">Average Score</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-purple-600">
                {candidates.length - interviewResults.length}
              </div>
              <div className="text-sm text-secondary-600">Remaining</div>
            </div>
          </div>
        </div>
      )}
    </motion.div>
  )
} 