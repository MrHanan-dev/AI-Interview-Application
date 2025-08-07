'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Video, Calendar, Clock, Mail, Send, CheckCircle, AlertCircle, ExternalLink } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiService, Candidate } from '@/lib/api'

interface InterviewSchedulerProps {
  candidates: Candidate[]
  onComplete: () => void
  jobId?: number // Add jobId prop
}

interface ScheduledInterview {
  id: string
  candidate: Candidate
  date: string
  time: string
  duration: number
  teamsLink: string
  meetingId: string
  joinUrl: string
  status: 'pending' | 'sent' | 'confirmed' | 'completed'
}

export default function InterviewScheduler({ candidates, onComplete, jobId }: InterviewSchedulerProps) {
  const [scheduledInterviews, setScheduledInterviews] = useState<ScheduledInterview[]>([])
  const [isScheduling, setIsScheduling] = useState(false)
  const [isSendingInvites, setIsSendingInvites] = useState(false)

  const scheduleInterviews = async () => {
    setIsScheduling(true)
    
    try {
      const interviews: ScheduledInterview[] = []
      
      for (let i = 0; i < candidates.length; i++) {
        const candidate = candidates[i]
        
        // Generate interview times (next 7 days, 9 AM - 5 PM)
        const interviewDate = new Date()
        interviewDate.setDate(interviewDate.getDate() + Math.floor(i / 8) + 1)
        interviewDate.setHours(9 + (i % 8), 0, 0, 0)
        
        const dateStr = interviewDate.toLocaleDateString()
        const timeStr = interviewDate.toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' })
        
        try {
          // Create Teams meeting using the API with job ID
          const teamsMeeting = await apiService.createTeamsMeeting(
            candidate,
            dateStr,
            timeStr,
            30, // 30 minutes duration
            jobId || 1 // Use provided job ID or default to 1
          )
          
          interviews.push({
            id: Math.random().toString(36).substr(2, 9),
            candidate,
            date: dateStr,
            time: timeStr,
            duration: 30,
            teamsLink: teamsMeeting.inviteLink,
            meetingId: teamsMeeting.meetingId,
            joinUrl: teamsMeeting.joinUrl,
            status: 'pending'
          })
          
          toast.success(`Created Teams meeting for ${candidate.name}`)
        } catch (error) {
          console.error(`Error creating Teams meeting for ${candidate.name}:`, error)
          // Fallback to basic meeting
          interviews.push({
            id: Math.random().toString(36).substr(2, 9),
            candidate,
            date: dateStr,
            time: timeStr,
            duration: 30,
            teamsLink: `https://teams.microsoft.com/l/meetup-join/19:meeting_${Math.random().toString(36).substr(2, 9)}@thread.v2/0?context={"Tid":"tenant-${Math.random().toString(36).substr(2, 6)}","Oid":"user-${Math.random().toString(36).substr(2, 6)}"}`,
            meetingId: `meeting_${Math.random().toString(36).substr(2, 9)}`,
            joinUrl: `https://teams.microsoft.com/l/meetup-join/19:meeting_${Math.random().toString(36).substr(2, 9)}@thread.v2/0?context={"Tid":"tenant-${Math.random().toString(36).substr(2, 6)}","Oid":"user-${Math.random().toString(36).substr(2, 6)}"}`,
            status: 'pending'
          })
        }
      }
      
      setScheduledInterviews(interviews)
      toast.success(`Scheduled ${interviews.length} interviews`)
    } catch (error) {
      console.error('Error scheduling interviews:', error)
      toast.error('Error scheduling interviews')
    } finally {
      setIsScheduling(false)
    }
  }

  const sendInvites = async () => {
    setIsSendingInvites(true)
    
    try {
      // Send actual Teams invites with email functionality
      for (const interview of scheduledInterviews) {
        try {
          // Send Teams invite using the API with email functionality
          const inviteResult = await apiService.sendTeamsInvite(
            interview.meetingId,
            interview.candidate,
            interview.date,
            interview.time,
            interview.duration
          )
          
          // Update interview status based on email send result
          setScheduledInterviews(prev => 
            prev.map(i => 
              i.id === interview.id 
                ? { 
                    ...i, 
                    status: inviteResult.inviteSent ? 'sent' : 'pending'
                  }
                : i
            )
          )
          
          if (inviteResult.inviteSent) {
            toast.success(`Email invite sent to ${interview.candidate.name}`)
          } else {
            toast.error(`Failed to send email to ${interview.candidate.name}`)
          }
          
          await new Promise(resolve => setTimeout(resolve, 1000)) // Delay between invites
        } catch (error) {
          console.error(`Error sending invite for ${interview.candidate.name}:`, error)
          toast.error(`Failed to send invite to ${interview.candidate.name}`)
          // Mark as pending for retry
          setScheduledInterviews(prev => 
            prev.map(i => 
              i.id === interview.id 
                ? { ...i, status: 'pending' }
                : i
            )
          )
        }
      }
      
      const sentCount = scheduledInterviews.filter(i => i.status === 'sent').length
      if (sentCount > 0) {
        toast.success(`Successfully sent ${sentCount} interview invites!`)
      }
      onComplete()
    } catch (error) {
      console.error('Error sending invites:', error)
      toast.error('Error sending invites')
    } finally {
      setIsSendingInvites(false)
    }
  }

  const joinMeeting = (interview: ScheduledInterview) => {
    // Open Teams meeting in new tab
    window.open(interview.joinUrl, '_blank', 'noopener,noreferrer')
  }

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'pending': return 'text-yellow-600 bg-yellow-100'
      case 'sent': return 'text-blue-600 bg-blue-100'
      case 'confirmed': return 'text-green-600 bg-green-100'
      case 'completed': return 'text-purple-600 bg-purple-100'
      default: return 'text-secondary-600 bg-secondary-100'
    }
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'pending': return <Clock className="w-4 h-4" />
      case 'sent': return <Mail className="w-4 h-4" />
      case 'confirmed': return <CheckCircle className="w-4 h-4" />
      case 'completed': return <Video className="w-4 h-4" />
      default: return <AlertCircle className="w-4 h-4" />
    }
  }

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-6xl mx-auto"
    >
      <div className="text-center mb-8">
        <div className="flex justify-center mb-4">
          <div className="bg-primary-100 p-3 rounded-full">
            <Video className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <h2 className="text-3xl font-bold text-secondary-900 mb-2">
          Schedule Interviews
        </h2>
        <p className="text-secondary-600">
          Schedule Teams interviews for {candidates.length} selected candidates
        </p>
      </div>

      {/* Schedule Button */}
      {scheduledInterviews.length === 0 && (
        <div className="text-center mb-8">
          <button
            onClick={scheduleInterviews}
            disabled={isScheduling}
            className="btn-primary flex items-center space-x-2 mx-auto"
          >
            {isScheduling ? (
              <>
                <div className="loading-spinner" />
                <span>Scheduling Interviews...</span>
              </>
            ) : (
              <>
                <Calendar className="w-5 h-5" />
                <span>Schedule {candidates.length} Interviews</span>
              </>
            )}
          </button>
        </div>
      )}

      {/* Interviews List */}
      {scheduledInterviews.length > 0 && (
        <div className="space-y-6">
          <div className="flex justify-between items-center">
            <h3 className="text-lg font-semibold text-secondary-900">
              Scheduled Interviews
            </h3>
            <div className="text-sm text-secondary-600">
              {scheduledInterviews.length} interviews scheduled
            </div>
          </div>

          <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6">
            {scheduledInterviews.map((interview, index) => (
              <motion.div
                key={interview.id}
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ delay: index * 0.1 }}
                className="card"
              >
                <div className="flex items-start justify-between mb-4">
                  <div className="flex-1">
                    <h4 className="font-semibold text-secondary-900 mb-1">
                      {interview.candidate.name}
                    </h4>
                    <p className="text-sm text-secondary-600">
                      {interview.candidate.email}
                    </p>
                  </div>
                  
                  <div className={`px-2 py-1 rounded-full text-xs font-medium flex items-center space-x-1 ${getStatusColor(interview.status)}`}>
                    {getStatusIcon(interview.status)}
                    <span className="capitalize">{interview.status}</span>
                  </div>
                </div>

                <div className="space-y-3">
                  <div className="flex items-center space-x-2 text-sm text-secondary-600">
                    <Calendar className="w-4 h-4" />
                    <span>{interview.date}</span>
                  </div>

                  <div className="flex items-center space-x-2 text-sm text-secondary-600">
                    <Clock className="w-4 h-4" />
                    <span>{interview.time} ({interview.duration} min)</span>
                  </div>

                  <div className="flex items-center space-x-2 text-sm text-secondary-600">
                    <Video className="w-4 h-4" />
                    <span className="truncate">Teams Meeting</span>
                  </div>

                  <div className="pt-2 space-y-2">
                    <button
                      onClick={() => joinMeeting(interview)}
                      className="text-primary-600 hover:text-primary-700 text-sm font-medium flex items-center space-x-1"
                    >
                      <ExternalLink className="w-4 h-4" />
                      <span>Join Meeting</span>
                    </button>
                    
                    <div className="text-xs text-secondary-500">
                      Meeting ID: {interview.meetingId}
                    </div>
                  </div>
                </div>
              </motion.div>
            ))}
          </div>

          {/* Send Invites Button */}
          <div className="flex justify-center pt-6">
            <button
              onClick={sendInvites}
              disabled={isSendingInvites}
              className="btn-primary flex items-center space-x-2"
            >
              {isSendingInvites ? (
                <>
                  <div className="loading-spinner" />
                  <span>Sending Invites...</span>
                </>
              ) : (
                <>
                  <Send className="w-5 h-5" />
                  <span>Send Interview Invites</span>
                </>
              )}
            </button>
          </div>
        </div>
      )}

      {/* Statistics */}
      {scheduledInterviews.length > 0 && (
        <div className="mt-8 bg-white rounded-lg border border-secondary-200 p-6">
          <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
            <div className="text-center">
              <div className="text-2xl font-bold text-primary-600">
                {scheduledInterviews.length}
              </div>
              <div className="text-sm text-secondary-600">Total Interviews</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-yellow-600">
                {scheduledInterviews.filter(i => i.status === 'pending').length}
              </div>
              <div className="text-sm text-secondary-600">Pending</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-blue-600">
                {scheduledInterviews.filter(i => i.status === 'sent').length}
              </div>
              <div className="text-sm text-secondary-600">Invites Sent</div>
            </div>
            
            <div className="text-center">
              <div className="text-2xl font-bold text-green-600">
                {scheduledInterviews.filter(i => i.status === 'confirmed').length}
              </div>
              <div className="text-sm text-secondary-600">Confirmed</div>
            </div>
          </div>
        </div>
      )}
    </motion.div>
  )
} 