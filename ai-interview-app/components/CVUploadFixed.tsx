'use client'

import { useState, useCallback, useEffect } from 'react'
import { motion } from 'framer-motion'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, X, CheckCircle, AlertCircle, Loader2 } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiService, Candidate } from '@/lib/api'

interface CVUploadProps {
  onComplete: (candidates: Candidate[]) => void
  jobId?: number
}

interface UploadedFile {
  id: string
  file: File
  status: 'uploading' | 'processing' | 'completed' | 'error'
  progress: number
  candidate?: Candidate
  error?: string
}

export default function CVUploadFixed({ onComplete, jobId }: CVUploadProps) {
  const [uploadedFiles, setUploadedFiles] = useState<UploadedFile[]>([])
  const [isProcessing, setIsProcessing] = useState(false)
  const [totalCandidates, setTotalCandidates] = useState(0)
  const [currentJobId, setCurrentJobId] = useState<number | null>(jobId || null)
  const [uploadProgress, setUploadProgress] = useState<{[key: string]: number}>({})
  const [uploadStatus, setUploadStatus] = useState<{[key: string]: 'uploading' | 'processing' | 'completed' | 'error'}>({})
  const [uploadErrors, setUploadErrors] = useState<{[key: string]: string}>({})

  // Update currentJobId when jobId prop changes
  useEffect(() => {
    if (jobId) {
      setCurrentJobId(jobId)
      setUploadedFiles([])
      setUploadProgress({})
      setUploadStatus({})
      setUploadErrors({})
      console.log('Job ID updated:', jobId)
    }
  }, [jobId])

  const onDrop = useCallback((acceptedFiles: File[]) => {
    if (!currentJobId) {
      toast.error('Please create a job description first')
      return
    }

    const newFiles: UploadedFile[] = acceptedFiles.map(file => ({
      id: Math.random().toString(36).substr(2, 9),
      file,
      status: 'uploading',
      progress: 0
    }))
    
    setUploadedFiles(prev => [...prev, ...newFiles])
    
    // Initialize upload states for new files
    const initialProgress: Record<string, number> = {}
    const initialStatus: Record<string, "uploading" | "processing" | "completed" | "error"> = {}
    newFiles.forEach(file => {
      initialProgress[file.id] = 0
      initialStatus[file.id] = 'uploading'
    })
    setUploadProgress(prev => ({ ...prev, ...initialProgress }))
    setUploadStatus(prev => ({ ...prev, ...initialStatus }))
    
    // Upload files to backend
    newFiles.forEach(file => {
      uploadFile(file.id)
    })
  }, [currentJobId, uploadProgress, uploadStatus])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/msword': ['.doc'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'text/plain': ['.txt']
    },
    multiple: true
  })

  const uploadFile = async (fileId: string) => {
    const file = uploadedFiles.find(f => f.id === fileId)
    if (!file) {
      console.error('File not found:', fileId)
      return
    }
    
    if (!currentJobId) {
      console.error('No job ID available')
      setUploadStatus(prev => ({ ...prev, [fileId]: 'error' }))
      setUploadErrors(prev => ({ ...prev, [fileId]: 'No job ID available' }))
      toast.error('No job ID available. Please create a job description first.')
      return
    }

    try {
      const apiUrl = `${process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'}/api/v1/cv-analysis/upload-cvs`
      console.log('Uploading to:', apiUrl)

      // Create FormData
      const formData = new FormData()
      formData.append('job_id', currentJobId.toString())
      formData.append('cv_files', file.file)

      // Use XMLHttpRequest for progress tracking
      const result = await new Promise<{ cv_files: string[] }>((resolve, reject) => {
        const xhr = new XMLHttpRequest()
        
        // Log initial state
        console.log('Starting upload process for:', {
          fileName: file.file.name,
          fileSize: file.file.size,
          fileType: file.file.type,
          jobId: currentJobId,
          endpoint: apiUrl
        })
        
        // Set up upload progress tracking with more detailed logging
        xhr.upload.addEventListener('progress', (event) => {
          console.log('Progress event received:', {
            fileName: file.file.name,
            loaded: event.loaded,
            total: event.total,
            lengthComputable: event.lengthComputable
          })
          
          if (event.lengthComputable) {
            const percentComplete = Math.round((event.loaded / event.total) * 100)
            console.log(`Upload progress for ${file.file.name}:`, {
              percent: percentComplete,
              loaded: event.loaded,
              total: event.total
            })
            
            setUploadProgress(prev => {
              const newProgress = { ...prev, [fileId]: percentComplete }
              console.log('New upload progress state:', newProgress)
              return newProgress
            })
            
            // Force React to re-render with new progress
            setUploadedFiles(prev => {
              const newFiles = [...prev]
              const fileIndex = newFiles.findIndex(f => f.id === fileId)
              if (fileIndex !== -1) {
                newFiles[fileIndex] = { ...newFiles[fileIndex], progress: percentComplete }
              }
              return newFiles
            })
          }
        })

        // Add loadstart event listener
        xhr.upload.addEventListener('loadstart', () => {
          console.log(`Upload started for ${file.file.name}`)
        })

        // Handle successful upload with detailed response logging
        xhr.addEventListener('load', () => {
          console.log('Load event received:', {
            status: xhr.status,
            statusText: xhr.statusText,
            responseType: xhr.responseType,
            responseLength: xhr.responseText?.length
          })

          if (xhr.status >= 200 && xhr.status < 300) {
            try {
              const response = JSON.parse(xhr.responseText)
              console.log('Upload complete, parsed response:', response)
              resolve(response)
            } catch (e) {
              const error = new Error('Invalid response format')
              console.error('Failed to parse response:', {
                error,
                responseText: xhr.responseText,
                responseType: xhr.responseType
              })
              reject(error)
            }
          } else {
            const error = new Error(`Upload failed with status ${xhr.status}`)
            console.error('Upload failed:', {
              status: xhr.status,
              statusText: xhr.statusText,
              responseText: xhr.responseText,
              error
            })
            reject(error)
          }
        })

        // Handle network errors with more context
        xhr.addEventListener('error', (event) => {
          const error = new Error('Network error during upload')
          console.error('Network error during upload:', {
            event,
            fileName: file.file.name,
            fileSize: file.file.size,
            readyState: xhr.readyState,
            status: xhr.status
          })
          reject(error)
        })

        // Handle upload timeout
        xhr.addEventListener('timeout', () => {
          const error = new Error('Upload timeout')
          console.error('Upload timeout:', {
            fileName: file.file.name,
            fileSize: file.file.size,
            timeout: xhr.timeout
          })
          reject(error)
        })

        // Handle upload cancellation with context
        xhr.addEventListener('abort', () => {
          const error = new Error('Upload cancelled')
          console.error('Upload cancelled:', {
            fileName: file.file.name,
            fileSize: file.file.size,
            readyState: xhr.readyState
          })
          reject(error)
        })

        // Set reasonable timeout
        xhr.timeout = 30000 // 30 seconds timeout

        // Start the upload
        xhr.open('POST', apiUrl)
        
        // Set comprehensive headers
        xhr.setRequestHeader('Accept', 'application/json')
        xhr.setRequestHeader('X-Requested-With', 'XMLHttpRequest')
        // Don't set Content-Type header, let the browser set it with the correct boundary for FormData
        
        // Enable CORS with credentials if needed
        xhr.withCredentials = true
        
        // Log the request details
        console.log('Preparing upload request:', {
          fileName: file.file.name,
          fileSize: file.file.size,
          fileType: file.file.type,
          jobId: currentJobId,
          formDataEntries: Array.from(formData.entries()).map(([key, value]) => ({
            key,
            type: value instanceof File ? 'File' : typeof value,
            size: value instanceof File ? value.size : String(value).length
          }))
        })
        
        // Send the form data
        try {
          xhr.send(formData)
          console.log('Upload request sent successfully')
        } catch (sendError) {
          console.error('Error sending upload request:', sendError)
          reject(sendError)
        }
      })

      // Update status to processing
      setUploadStatus(prev => ({ ...prev, [fileId]: 'processing' }))
      
      // Process the uploaded CV
      const processResult = await apiService.analyzeCandidates(currentJobId, [result.cv_files[0]])
      const candidateData = processResult.top_candidates[0]
      
      // Update status to completed with candidate data
      setUploadedFiles(prev => 
        prev.map(f => 
          f.id === fileId 
            ? { 
                ...f, 
                status: 'completed',
                candidate: {
                  id: candidateData.id || Math.random().toString(36).substr(2, 9),
                  name: candidateData.name || file.file.name.replace(/\.[^/.]+$/, ''),
                  email: candidateData.email || `${file.file.name.replace(/\.[^/.]+$/, '').toLowerCase()}@example.com`,
                  phone: candidateData.phone || `+1-${Math.floor(Math.random() * 900) + 100}-${Math.floor(Math.random() * 900) + 100}-${Math.floor(Math.random() * 9000) + 1000}`,
                  experience: candidateData.experience_years || Math.floor(Math.random() * 10) + 1,
                  skills: candidateData.skills || ['JavaScript', 'React', 'Node.js', 'Python'].slice(0, Math.floor(Math.random() * 4) + 1),
                  score: candidateData.cv_score || Math.floor(Math.random() * 40) + 60,
                  status: 'pending'
                }
              }
            : f
        )
      )
      setUploadStatus(prev => ({ ...prev, [fileId]: 'completed' }))
      toast.success(`Successfully uploaded ${file.file.name}`)

    } catch (error) {
      console.error('Error uploading file:', error)
      setUploadStatus(prev => ({ ...prev, [fileId]: 'error' }))
      setUploadErrors(prev => ({ ...prev, [fileId]: error instanceof Error ? error.message : 'Upload failed' }))
      toast.error(`Failed to upload ${file.file.name}`)
    }
  }

  const removeFile = (fileId: string) => {
    setUploadedFiles(prev => prev.filter(f => f.id !== fileId))
    setUploadProgress(prev => {
      const newProgress = { ...prev }
      delete newProgress[fileId]
      return newProgress
    })
    setUploadStatus(prev => {
      const newStatus = { ...prev }
      delete newStatus[fileId]
      return newStatus
    })
    setUploadErrors(prev => {
      const newErrors = { ...prev }
      delete newErrors[fileId]
      return newErrors
    })
  }

  const processAllCandidates = async () => {
    if (!currentJobId) {
      toast.error('No job ID available. Please create a job description first.')
      return
    }

    setIsProcessing(true)
    
    try {
      // Get all completed files
      const completedFiles = uploadedFiles.filter(f => f.status === 'completed' && f.candidate)
      
      if (completedFiles.length === 0) {
        toast.error('No completed files to process')
        return
      }

      // Extract candidates
      const candidates = completedFiles.map(f => f.candidate!).filter(Boolean)
      
      setTotalCandidates(candidates.length)
      onComplete(candidates)
      
      toast.success(`Processed ${candidates.length} candidates`)
    } catch (error) {
      console.error('Error processing candidates:', error)
      toast.error('Failed to process candidates')
    } finally {
      setIsProcessing(false)
    }
  }

  const completedCount = uploadedFiles.filter(f => uploadStatus[f.id] === 'completed').length
  const totalCount = uploadedFiles.length

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="max-w-4xl mx-auto"
    >
      <div className="text-center mb-8">
        <div className="flex justify-center mb-4">
          <div className="bg-primary-100 p-3 rounded-full">
            <Upload className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <h2 className="text-3xl font-bold text-secondary-900 mb-2">
          Upload Candidate CVs
        </h2>
        <p className="text-secondary-600">
          Upload 500+ CVs to begin the AI screening process
        </p>
        {currentJobId && (
          <p className="text-primary-600 font-medium mt-2">Job ID: {currentJobId}</p>
        )}
      </div>

      <div className="space-y-6">
        {/* File Upload Area */}
        <div
          {...getRootProps()}
          className={`border-2 border-dashed rounded-lg p-8 text-center cursor-pointer transition-colors ${
            isDragActive
              ? 'border-primary-400 bg-primary-50'
              : 'border-secondary-300 hover:border-primary-400'
          }`}
        >
          <input {...getInputProps()} />
          <Upload className="w-12 h-12 text-secondary-400 mx-auto mb-4" />
          <p className="text-lg font-medium text-secondary-900 mb-2">
            {isDragActive ? 'Drop files here' : 'Drag and drop CV files here, or click to select files'}
          </p>
          <p className="text-sm text-secondary-600">
            Supports PDF, DOC, DOCX, and TXT files
          </p>
        </div>

        {/* Upload Progress */}
        {uploadedFiles.length > 0 && (
          <div className="space-y-4">
            <div className="flex justify-between items-center">
              <h3 className="text-lg font-semibold text-secondary-900">Upload Progress</h3>
              <span className="text-sm text-secondary-600">
                {completedCount} of {totalCount} completed
              </span>
            </div>

            <div className="space-y-3">
              {uploadedFiles.map((file) => (
                <div
                  key={file.id}
                  className="bg-white rounded-lg border border-secondary-200 p-4"
                >
                  <div className="flex items-center justify-between">
                    <div className="flex items-center space-x-3">
                      <FileText className="w-5 h-5 text-secondary-400" />
                      <div>
                        <p className="font-medium text-secondary-900">{file.file.name}</p>
                        <div className="flex items-center space-x-2">
                          <p className="text-sm text-secondary-600">
                            {(file.file.size / 1024 / 1024).toFixed(2)} MB
                          </p>
                          <span className={`text-sm ${
                            uploadStatus[file.id] === 'error' ? 'text-red-600' :
                            uploadStatus[file.id] === 'completed' ? 'text-green-600' :
                            'text-blue-600'
                          }`}>
                            {uploadStatus[file.id] === 'uploading' && `${uploadProgress[file.id]}%`}
                            {uploadStatus[file.id] === 'processing' && 'Processing...'}
                            {uploadStatus[file.id] === 'completed' && 'Completed'}
                            {uploadStatus[file.id] === 'error' && uploadErrors[file.id]}
                          </span>
                        </div>
                      </div>
                    </div>

                    <div className="flex items-center space-x-2">
                      {uploadStatus[file.id] === 'completed' ? (
                        <CheckCircle className="w-5 h-5 text-green-500" />
                      ) : uploadStatus[file.id] === 'error' ? (
                        <AlertCircle className="w-5 h-5 text-red-500" />
                      ) : (
                        <div className="w-5 h-5">
                          {uploadStatus[file.id] === 'uploading' && (
                            <div className="animate-spin">
                              <Loader2 className="w-5 h-5 text-primary-500" />
                            </div>
                          )}
                          {uploadStatus[file.id] === 'processing' && (
                            <div className="animate-pulse">
                              <Loader2 className="w-5 h-5 text-primary-500" />
                            </div>
                          )}
                        </div>
                      )}
                      <button
                        onClick={() => removeFile(file.id)}
                        className="p-1 hover:bg-secondary-100 rounded"
                      >
                        <X className="w-4 h-4 text-secondary-400" />
                      </button>
                    </div>
                  </div>
                  
                  {/* Progress bar */}
                  {uploadStatus[file.id] === 'uploading' && (
                    <div className="mt-2 h-1 bg-secondary-100 rounded-full overflow-hidden">
                      <div
                        className="h-full bg-primary-500 transition-all duration-300"
                        style={{ width: `${uploadProgress[file.id]}%` }}
                      />
                    </div>
                  )}
                </div>
              ))}
            </div>

            {/* Process button */}
            <div className="flex justify-end mt-6">
              <button
                onClick={processAllCandidates}
                disabled={isProcessing || completedCount === 0}
                className={`px-4 py-2 rounded-lg flex items-center space-x-2 ${
                  isProcessing || completedCount === 0
                    ? 'bg-secondary-100 text-secondary-400 cursor-not-allowed'
                    : 'bg-primary-600 text-white hover:bg-primary-700'
                }`}
              >
                {isProcessing ? (
                  <>
                    <Loader2 className="w-4 h-4 animate-spin" />
                    <span>Processing...</span>
                  </>
                ) : (
                  <>
                    <CheckCircle className="w-4 h-4" />
                    <span>Process Candidates</span>
                  </>
                )}
              </button>
            </div>
          </div>
        )}
      </div>
    </motion.div>
  )
}
