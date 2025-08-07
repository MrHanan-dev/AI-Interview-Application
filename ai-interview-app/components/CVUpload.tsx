'use client'

import { useState, useCallback } from 'react'
import { motion } from 'framer-motion'
import { useDropzone } from 'react-dropzone'
import { Upload, FileText, Users, CheckCircle, AlertCircle, X, Download } from 'lucide-react'
import toast from 'react-hot-toast'
import { apiService, Candidate } from '@/lib/api'

interface CVUploadProps {
  onComplete: (candidates: Candidate[]) => void
  jobId?: number | null
}

export default function CVUpload({ onComplete, jobId }: CVUploadProps) {
  const [uploadedFiles, setUploadedFiles] = useState<File[]>([])
  const [isUploading, setIsUploading] = useState(false)
  const [uploadProgress, setUploadProgress] = useState(0)
  const [analysisResults, setAnalysisResults] = useState<Candidate[]>([])

  const onDrop = useCallback((acceptedFiles: File[]) => {
    const newFiles = acceptedFiles.filter(file => 
      file.type === 'application/pdf' || 
      file.type === 'application/vnd.openxmlformats-officedocument.wordprocessingml.document' ||
      file.type === 'application/msword'
    )
    
    if (newFiles.length !== acceptedFiles.length) {
      toast.error('Some files were skipped. Only PDF and Word documents are supported.')
    }
    
    setUploadedFiles(prev => [...prev, ...newFiles])
  }, [])

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': ['.docx'],
      'application/msword': ['.doc']
    },
    multiple: true
  })

  const removeFile = (index: number) => {
    setUploadedFiles(prev => prev.filter((_, i) => i !== index))
  }

  const handleUpload = async () => {
    if (uploadedFiles.length === 0) {
      toast.error('Please select files to upload')
      return
    }

    setIsUploading(true)
    setUploadProgress(0)

    try {
      // Simulate upload progress
      const progressInterval = setInterval(() => {
        setUploadProgress(prev => {
          if (prev >= 90) {
            clearInterval(progressInterval)
            return prev
          }
          return prev + 10
        })
      }, 200)

      // Upload files
      const formData = new FormData()
      uploadedFiles.forEach(file => {
        formData.append('cv_files', file)
      })
      formData.append('job_id', (jobId || 1).toString())

      // Upload CVs
      const uploadResult = await apiService.uploadCVs(jobId || 1, uploadedFiles)
      
      clearInterval(progressInterval)
      setUploadProgress(100)
      
      // Analyze candidates using the uploaded files
      const analysisResult = await apiService.analyzeCandidates(jobId || 1, uploadResult.cv_files)
      
      if (analysisResult.top_candidates) {
        // Convert backend candidates to frontend format
        const realCandidates: Candidate[] = analysisResult.top_candidates.map((candidate: any) => ({
          id: candidate.id.toString(),
          name: candidate.name,
          email: candidate.email,
          phone: candidate.phone,
          experience: candidate.experience_years,
          skills: candidate.skills || [],
          score: candidate.score || candidate.cv_score || 0,
          status: candidate.status || 'pending'
        }))
        
        toast.success(`Successfully analyzed ${realCandidates.length} CVs!`)
        setAnalysisResults(realCandidates)
        onComplete(realCandidates)
      } else {
        throw new Error('Analysis failed')
      }
      
    } catch (error) {
      console.error('Upload error:', error)
      toast.error('Failed to upload CVs. Please try again.')
    } finally {
      setIsUploading(false)
      setUploadProgress(0)
    }
  }

  return (
    <div className="max-w-6xl mx-auto">
      <motion.div
        initial={{ opacity: 0, y: 20 }}
        animate={{ opacity: 1, y: 0 }}
        transition={{ duration: 0.5 }}
        className="bg-white rounded-2xl shadow-xl border border-gray-200 overflow-hidden"
      >
        {/* Header */}
        <div className="bg-gradient-to-r from-green-600 to-blue-600 px-8 py-6">
          <div className="flex items-center space-x-4">
            <div className="flex-shrink-0">
              <div className="h-12 w-12 bg-white/20 rounded-xl flex items-center justify-center">
                <Upload className="h-6 w-6 text-white" />
              </div>
            </div>
            <div>
              <h2 className="text-2xl font-bold text-white">Upload Candidate CVs</h2>
              <p className="text-green-100 mt-1">Upload multiple CV files for AI-powered analysis</p>
            </div>
          </div>
        </div>

        <div className="p-8 space-y-6">
          {/* Upload Area */}
          <div
            {...getRootProps()}
            className={`border-2 border-dashed rounded-xl p-8 text-center transition-all duration-200 cursor-pointer ${
              isDragActive
                ? 'border-blue-500 bg-blue-50'
                : 'border-gray-300 hover:border-blue-400 hover:bg-gray-50'
            }`}
          >
            <input {...getInputProps()} />
            <div className="flex flex-col items-center space-y-4">
              <div className="h-16 w-16 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center">
                <Upload className="h-8 w-8 text-white" />
              </div>
              <div>
                <p className="text-lg font-semibold text-gray-900">
                  {isDragActive ? 'Drop files here' : 'Drag & drop CV files here'}
                </p>
                <p className="text-gray-500 mt-1">
                  or click to browse files (PDF, DOC, DOCX)
                </p>
              </div>
              <div className="flex items-center space-x-2 text-sm text-gray-500">
                <FileText className="h-4 w-4" />
                <span>Supports PDF, Word documents</span>
              </div>
            </div>
          </div>

          {/* Uploaded Files */}
          {uploadedFiles.length > 0 && (
            <motion.div
              initial={{ opacity: 0, height: 0 }}
              animate={{ opacity: 1, height: 'auto' }}
              className="space-y-3"
            >
              <h3 className="text-lg font-semibold text-gray-900 flex items-center space-x-2">
                <FileText className="h-5 w-5" />
                <span>Selected Files ({uploadedFiles.length})</span>
              </h3>
              
              <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-4">
                {uploadedFiles.map((file, index) => (
                  <motion.div
                    key={index}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: index * 0.1 }}
                    className="bg-gray-50 rounded-lg p-4 flex items-center justify-between"
                  >
                    <div className="flex items-center space-x-3 min-w-0 flex-1">
                      <div className="h-10 w-10 bg-blue-100 rounded-lg flex items-center justify-center flex-shrink-0">
                        <FileText className="h-5 w-5 text-blue-600" />
                      </div>
                      <div className="min-w-0 flex-1">
                        <p className="text-sm font-medium text-gray-900 truncate">
                          {file.name}
                        </p>
                        <p className="text-xs text-gray-500">
                          {(file.size / 1024 / 1024).toFixed(2)} MB
                        </p>
                      </div>
                    </div>
                    <button
                      onClick={() => removeFile(index)}
                      className="ml-2 p-1 text-gray-400 hover:text-red-500 transition-colors"
                    >
                      <X className="h-4 w-4" />
                    </button>
                  </motion.div>
                ))}
              </div>
            </motion.div>
          )}

          {/* Upload Progress */}
          {isUploading && (
            <motion.div
              initial={{ opacity: 0 }}
              animate={{ opacity: 1 }}
              className="space-y-3"
            >
              <div className="flex items-center justify-between">
                <span className="text-sm font-medium text-gray-700">Uploading and analyzing...</span>
                <span className="text-sm text-gray-500">{uploadProgress}%</span>
              </div>
              <div className="w-full bg-gray-200 rounded-full h-2">
                <motion.div
                  className="bg-gradient-to-r from-blue-500 to-purple-600 h-2 rounded-full"
                  initial={{ width: 0 }}
                  animate={{ width: `${uploadProgress}%` }}
                  transition={{ duration: 0.3 }}
                />
              </div>
            </motion.div>
          )}

          {/* Analysis Results */}
          {analysisResults.length > 0 && (
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              className="bg-green-50 border border-green-200 rounded-xl p-6"
            >
              <div className="flex items-center space-x-3 mb-4">
                <CheckCircle className="h-6 w-6 text-green-600" />
                <h3 className="text-lg font-semibold text-green-900">
                  Analysis Complete!
                </h3>
              </div>
              <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
                <div className="bg-white rounded-lg p-4 text-center">
                  <div className="text-2xl font-bold text-blue-600">{analysisResults.length}</div>
                  <div className="text-sm text-gray-600">Candidates Analyzed</div>
                </div>
                <div className="bg-white rounded-lg p-4 text-center">
                  <div className="text-2xl font-bold text-green-600">
                    {analysisResults.filter(c => c.score >= 80).length}
                  </div>
                  <div className="text-sm text-gray-600">High Scores (80%+)</div>
                </div>
                <div className="bg-white rounded-lg p-4 text-center">
                  <div className="text-2xl font-bold text-purple-600">
                    {Math.round(analysisResults.reduce((acc, c) => acc + (c.score || 0), 0) / analysisResults.length)}%
                  </div>
                  <div className="text-sm text-gray-600">Average Score</div>
                </div>
              </div>
            </motion.div>
          )}

          {/* Action Buttons */}
          <div className="flex justify-end space-x-4">
            {uploadedFiles.length > 0 && !isUploading && analysisResults.length === 0 && (
              <motion.button
                onClick={handleUpload}
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                className="flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-200"
              >
                <Upload className="h-5 w-5" />
                <span>Analyze {uploadedFiles.length} CV{uploadedFiles.length !== 1 ? 's' : ''}</span>
              </motion.button>
            )}
          </div>
        </div>
      </motion.div>
    </div>
  )
} 