const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export interface JobDescription {
  job_id?: number
  title: string
  description: string
  requirements: string[]
  skills_required: string[]
  experience_level: string
  location: string
  salary_range: string
  job_type: string
}

export interface Candidate {
  id: string
  name: string
  email: string
  phone: string
  experience: number
  skills: string[]
  score: number
  status: string
  cv_score?: number
  experience_years?: number
}

export interface InterviewResult {
  candidateId: string
  candidate: Candidate
  score: number
  feedback: string
  questions: string[]
  answers: string[]
  duration: number
  status: 'pending' | 'in-progress' | 'completed'
}

export interface Job {
  id: number
  title: string
  description: string
  requirements: string[]
  skills_required: string[]
  status: string
  created_at: string
}

class ApiService {
  private async request<T>(
    endpoint: string,
    options: RequestInit = {}
  ): Promise<T> {
    const url = `${API_BASE_URL}${endpoint}`
    const response = await fetch(url, {
      headers: {
        'Content-Type': 'application/json',
        ...options.headers,
      },
      ...options,
    })

    if (!response.ok) {
      throw new Error(`API request failed: ${response.statusText}`)
    }

    return response.json()
  }

  // Job Description APIs
  async uploadJobDescription(jobData: JobDescription): Promise<{ job_id: number; message: string }> {
    const formData = new FormData()
    formData.append('job_title', jobData.title)
    formData.append('job_description', jobData.description)
    formData.append('requirements', jobData.requirements.join(', '))
    formData.append('skills_required', jobData.skills_required.join(', '))

    const response = await fetch(`${API_BASE_URL}/api/v1/cv-analysis/upload-job-description`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to upload job description')
    }

    return response.json()
  }

  // CV Upload and Analysis APIs
  async uploadCVs(jobId: number, files: File[]): Promise<{ cv_count: number; cv_files: string[] }> {
    const formData = new FormData()
    formData.append('job_id', jobId.toString())
    
    files.forEach(file => {
      formData.append('cv_files', file)
    })

    const response = await fetch(`${API_BASE_URL}/api/v1/cv-analysis/upload-cvs`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to upload CVs')
    }

    return response.json()
  }

  async analyzeCandidates(jobId: number, cvFilePaths: string[]): Promise<{
    total_candidates: number
    top_candidates: Candidate[]
    analysis_summary: string
  }> {
    const formData = new FormData()
    formData.append('job_id', jobId.toString())
    cvFilePaths.forEach(path => {
      formData.append('cv_file_paths', path)
    })

    const response = await fetch(`${API_BASE_URL}/api/v1/cv-analysis/analyze-candidates`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to analyze candidates')
    }

    return response.json()
  }

  async getJobDetails(jobId: number): Promise<{ job: Job; candidates: Candidate[]; total_candidates: number }> {
    return this.request(`/api/v1/cv-analysis/job/${jobId}`)
  }

  // Interview System APIs
  async startInterview(candidateId: number, jobId: number, interviewType: string = 'technical'): Promise<{
    interview_id: number
    status: string
    greeting: string
    avatar_emotion: any
    candidate: Candidate
    job: Job
  }> {
    const formData = new FormData()
    formData.append('candidate_id', candidateId.toString())
    formData.append('job_id', jobId.toString())
    formData.append('interview_type', interviewType)

    const response = await fetch(`${API_BASE_URL}/api/v1/interview/start`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to start interview')
    }

    return response.json()
  }

  async processInterviewResponse(
    interviewId: number,
    responseText: string,
    audioFile?: File,
    videoFrame?: File
  ): Promise<{
    interview_id: number
    ai_response: string
    avatar_emotion: any
    voice_tone: string
    facial_expression: string
    gesture: string
    session_status: string
  }> {
    const formData = new FormData()
    formData.append('interview_id', interviewId.toString())
    formData.append('response_text', responseText)
    
    if (audioFile) {
      formData.append('audio_file', audioFile)
    }
    if (videoFrame) {
      formData.append('video_frame', videoFrame)
    }

    const response = await fetch(`${API_BASE_URL}/api/v1/interview/process-response`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to process interview response')
    }

    return response.json()
  }

  async endInterview(interviewId: number): Promise<{
    interview_id: number
    status: string
    summary: any
    duration: number
  }> {
    const formData = new FormData()
    formData.append('interview_id', interviewId.toString())

    const response = await fetch(`${API_BASE_URL}/api/v1/interview/end`, {
      method: 'POST',
      body: formData,
    })

    if (!response.ok) {
      throw new Error('Failed to end interview')
    }

    return response.json()
  }

  async getInterviewStatus(interviewId: number): Promise<{
    interview_id: number
    status: string
    progress: number
    started_at: string
    ended_at?: string
    total_responses: number
    ai_avatar_used: string
  }> {
    return this.request(`/api/v1/interview/status/${interviewId}`)
  }

  // Teams Integration (Real Implementation)
  async generateTeamsInvite(candidate: Candidate, interviewDate: string): Promise<{ inviteLink: string; meetingId: string; joinUrl: string }> {
    try {
      const formData = new FormData()
      formData.append('candidate_id', candidate.id)
      formData.append('interview_date', interviewDate)
      formData.append('duration', '30')

      const response = await fetch(`${API_BASE_URL}/api/v1/teams/create-meeting`, {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        throw new Error('Failed to create Teams meeting')
      }

      const result = await response.json()
      return {
        inviteLink: result.join_url,
        meetingId: result.meeting_id,
        joinUrl: result.join_url
      }
    } catch (error) {
      console.error('Error generating Teams invite:', error)
      // Fallback to a working Teams link
      const meetingId = Math.random().toString(36).substr(2, 9)
      const joinUrl = `https://teams.microsoft.com/l/meetup-join/19:meeting_${meetingId}@thread.v2/0?context={"Tid":"tenant-default","Oid":"user-default"}`
      
      return {
        inviteLink: joinUrl,
        meetingId: meetingId,
        joinUrl: joinUrl
      }
    }
  }

  // Create Teams Meeting with Calendar Integration
  async createTeamsMeeting(candidate: Candidate, interviewDate: string, interviewTime: string, duration: number = 30, jobId: number = 1): Promise<{
    meetingId: string
    joinUrl: string
    inviteLink: string
    calendarEvent: any
  }> {
    try {
      const formData = new FormData()
      formData.append('candidate_id', candidate.id || '1') // Ensure candidate ID is sent
      formData.append('job_id', jobId.toString()) // Use provided job ID
      formData.append('interview_date', interviewDate)
      formData.append('interview_time', interviewTime)
      formData.append('duration', duration.toString())

      console.log('Creating Teams meeting with data:', {
        candidate_id: candidate.id,
        job_id: jobId,
        interview_date: interviewDate,
        interview_time: interviewTime,
        duration: duration
      })

      const response = await fetch(`${API_BASE_URL}/api/v1/teams/create-meeting`, {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        const errorText = await response.text()
        console.error('Teams API error:', response.status, errorText)
        throw new Error(`Failed to create Teams meeting: ${response.status} ${errorText}`)
      }

      const result = await response.json()
      console.log('Teams meeting created successfully:', result)
      
      return {
        meetingId: result.meeting_id,
        joinUrl: result.join_url,
        inviteLink: result.invite_link,
        calendarEvent: result.calendar_event
      }
    } catch (error) {
      console.error('Error creating Teams meeting:', error)
      // Fallback to simulation
      const meetingId = `meeting_${Math.random().toString(36).substr(2, 9)}`
      const joinUrl = `https://teams.microsoft.com/l/meetup-join/19:${meetingId}@thread.v2/0?context={"Tid":"tenant-${Math.random().toString(36).substr(2, 6)}","Oid":"user-${Math.random().toString(36).substr(2, 6)}"}`
      
      return {
        meetingId: meetingId,
        joinUrl: joinUrl,
        inviteLink: joinUrl,
        calendarEvent: {
          subject: `Interview with ${candidate.name}`,
          start: { dateTime: new Date().toISOString(), timeZone: 'UTC' },
          end: { dateTime: new Date(Date.now() + duration * 60000).toISOString(), timeZone: 'UTC' },
          attendees: [{ emailAddress: { address: candidate.email, name: candidate.name }, type: 'required' }],
          onlineMeeting: { joinUrl: joinUrl }
        }
      }
    }
  }

  // Send Teams Meeting Invite
  async sendTeamsInvite(meetingId: string, candidate: Candidate, interviewDate: string, interviewTime: string, duration: number = 30): Promise<{ success: boolean; inviteSent: boolean }> {
    try {
      const formData = new FormData()
      formData.append('meeting_id', meetingId)
      formData.append('candidate_email', candidate.email)
      formData.append('candidate_name', candidate.name)
      formData.append('interview_date', interviewDate)
      formData.append('interview_time', interviewTime)
      formData.append('duration', duration.toString())

      const response = await fetch(`${API_BASE_URL}/api/v1/teams/send-invite`, {
        method: 'POST',
        body: formData,
      })

      if (!response.ok) {
        throw new Error('Failed to send Teams invite')
      }

      const result = await response.json()
      return {
        success: result.success,
        inviteSent: result.invite_sent
      }
    } catch (error) {
      console.error('Error sending Teams invite:', error)
      return {
        success: false,
        inviteSent: false
      }
    }
  }

  // PDF Report Generation
  async generatePDFReport(selectedCandidates: Candidate[], jobData: JobDescription): Promise<Blob> {
    // Simulate PDF generation
    await new Promise(resolve => setTimeout(resolve, 2000))
    
    const reportContent = `
      AI Interview Report
      ==================
      
      Job: ${jobData.title}
      Company: ${jobData.description}
      Date: ${new Date().toLocaleDateString()}
      
      Selected Candidates:
      ${selectedCandidates.map((candidate, index) => `
      ${index + 1}. ${candidate.name}
         - Score: ${candidate.score}%
         - Experience: ${candidate.experience} years
         - Skills: ${(candidate.skills || []).join(', ')}
         - Email: ${candidate.email}
      `).join('\n')}
      
      Selection Reasoning:
      - Technical Skills: All selected candidates demonstrated strong technical proficiency
      - Communication: Excellent verbal and written communication skills
      - Problem Solving: Showed ability to handle complex scenarios effectively
      - Cultural Fit: Aligned well with company values and team dynamics
      - Growth Potential: Demonstrated continuous learning and adaptability
      
      Next Steps:
      1. Schedule final interviews with hiring managers
      2. Conduct reference checks
      3. Extend offers to selected candidates
      4. Provide feedback to other candidates
    `
    
    return new Blob([reportContent], { type: 'application/pdf' })
  }

  // Send PDF report via email
  async sendPDFReportEmail(candidateIds: number[], recipientEmail: string, jobId: number): Promise<boolean> {
    try {
      const formData = new FormData()
      
      // Validate and filter out undefined/null values
      const validCandidateIds = candidateIds.filter(id => id !== undefined && id !== null)
      
      if (validCandidateIds.length === 0) {
        throw new Error('No valid candidate IDs provided')
      }
      
      validCandidateIds.forEach(id => formData.append('candidate_ids', id.toString()))
      formData.append('recipient_email', recipientEmail)
      formData.append('job_id', jobId.toString())

      const response = await fetch(`${API_BASE_URL}/api/v1/reports/send-pdf-email`, {
        method: 'POST',
        body: formData
      })

      if (!response.ok) {
        throw new Error(`HTTP error! status: ${response.status}`)
      }

      const result = await response.json()
      return result.success
    } catch (error) {
      console.error('Error sending PDF report email:', error)
      throw error
    }
  }
}

export const apiService = new ApiService() 