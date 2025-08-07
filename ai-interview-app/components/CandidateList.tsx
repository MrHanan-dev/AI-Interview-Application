'use client'

import { useState } from 'react'
import { motion } from 'framer-motion'
import { Users, Star, Mail, Phone, Calendar, CheckCircle, Eye } from 'lucide-react'
import toast from 'react-hot-toast'
import { Candidate } from '@/lib/api'

interface CandidateListProps {
  candidates: Candidate[]
  onSelect: (selectedCandidates: Candidate[]) => void
}

export default function CandidateList({ candidates, onSelect }: CandidateListProps) {
  const [selectedCandidates, setSelectedCandidates] = useState<Candidate[]>([])
  const [searchTerm, setSearchTerm] = useState('')
  const [sortBy, setSortBy] = useState('score')
  const [isProcessing, setIsProcessing] = useState(false)

  const filteredCandidates = candidates
    .filter(candidate => 
      candidate.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
      candidate.email.toLowerCase().includes(searchTerm.toLowerCase()) ||
      candidate.skills.some((skill: string) => 
        skill.toLowerCase().includes(searchTerm.toLowerCase())
      )
    )
    .sort((a, b) => {
      if (sortBy === 'score') return b.score - a.score
      if (sortBy === 'experience') return b.experience - a.experience
      if (sortBy === 'name') return a.name.localeCompare(b.name)
      return 0
    })

  const handleCandidateSelect = (candidate: Candidate) => {
    const isSelected = selectedCandidates.find(c => c.id === candidate.id)
    if (isSelected) {
      setSelectedCandidates(prev => prev.filter(c => c.id !== candidate.id))
    } else {
      setSelectedCandidates(prev => [...prev, candidate])
    }
  }

  const handleSelectAll = () => {
    if (selectedCandidates.length === filteredCandidates.length) {
      setSelectedCandidates([])
    } else {
      setSelectedCandidates(filteredCandidates)
    }
  }

  const handleProceed = async () => {
    if (selectedCandidates.length === 0) {
      toast.error('Please select at least one candidate')
      return
    }

    setIsProcessing(true)
    try {
      // Simulate processing
      await new Promise(resolve => setTimeout(resolve, 2000))
      toast.success(`Selected ${selectedCandidates.length} candidates for interviews`)
      onSelect(selectedCandidates)
    } catch (error) {
      toast.error('Error processing selection')
    } finally {
      setIsProcessing(false)
    }
  }

  const getScoreColor = (score: number) => {
    if (score >= 90) return 'text-green-600 bg-green-100'
    if (score >= 80) return 'text-blue-600 bg-blue-100'
    if (score >= 70) return 'text-yellow-600 bg-yellow-100'
    if (score >= 60) return 'text-orange-600 bg-orange-100'
    return 'text-red-600 bg-red-100'
  }

  const getExperienceColor = (experience: number) => {
    if (experience >= 10) return 'text-purple-600 bg-purple-100'
    if (experience >= 5) return 'text-green-600 bg-green-100'
    if (experience >= 3) return 'text-blue-600 bg-blue-100'
    if (experience >= 1) return 'text-yellow-600 bg-yellow-100'
    return 'text-gray-600 bg-gray-100'
  }

  const formatScore = (score: number) => {
    return Math.round(score * 100) / 100
  }

  const formatExperience = (experience: number) => {
    if (experience === 0) return '0 years'
    if (experience === 1) return '1 year'
    return `${experience} years`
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
            <Users className="w-8 h-8 text-primary-600" />
          </div>
        </div>
        <h2 className="text-3xl font-bold text-secondary-900 mb-2">
          AI Screening Results
        </h2>
        <p className="text-secondary-600">
          Top {candidates.length} candidates shortlisted by AI analysis
        </p>
      </div>

      {/* Controls */}
      <div className="flex flex-col sm:flex-row justify-between items-center mb-6 space-y-4 sm:space-y-0">
        <div className="flex items-center space-x-4">
          <div className="relative">
            <input
              type="text"
              placeholder="Search candidates..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="input-field pl-10"
            />
            <Eye className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-secondary-400" />
          </div>

          <select
            value={sortBy}
            onChange={(e) => setSortBy(e.target.value)}
            className="input-field"
          >
            <option value="score">Sort by Score</option>
            <option value="experience">Sort by Experience</option>
            <option value="name">Sort by Name</option>
          </select>
        </div>

        <div className="flex items-center space-x-4">
          <button
            onClick={handleSelectAll}
            className="btn-secondary text-sm"
          >
            {selectedCandidates.length === filteredCandidates.length ? 'Deselect All' : 'Select All'}
          </button>

          <div className="text-sm text-secondary-600">
            {selectedCandidates.length} selected
          </div>
        </div>
      </div>

      {/* Candidates Grid */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8">
        {filteredCandidates.map((candidate, index) => (
          <motion.div
            key={candidate.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
            className={`card cursor-pointer transition-all duration-200 ${
              selectedCandidates.find(c => c.id === candidate.id)
                ? 'ring-2 ring-primary-500 bg-primary-50'
                : 'hover:shadow-lg'
            }`}
            onClick={() => handleCandidateSelect(candidate)}
          >
            <div className="flex items-start justify-between mb-4">
              <div className="flex-1">
                <h3 className="font-semibold text-secondary-900 mb-1">
                  {candidate.name || 'Unknown'}
                </h3>
                <p className="text-sm text-secondary-600 mb-2">
                  {formatExperience(candidate.experience)} experience
                </p>
              </div>
              
              <div className={`px-2 py-1 rounded-full text-xs font-medium ${getScoreColor(formatScore(candidate.score))}`}>
                {formatScore(candidate.score)}%
              </div>
            </div>

            <div className="space-y-3">
              {candidate.email && (
                <div className="flex items-center space-x-2 text-sm text-secondary-600">
                  <Mail className="w-4 h-4" />
                  <span className="truncate">{candidate.email}</span>
                </div>
              )}

              {candidate.phone && (
                <div className="flex items-center space-x-2 text-sm text-secondary-600">
                  <Phone className="w-4 h-4" />
                  <span>{candidate.phone}</span>
                </div>
              )}

              <div className="flex items-center space-x-2 text-sm text-secondary-600">
                <Calendar className="w-4 h-4" />
                <span>{formatExperience(candidate.experience)}</span>
                {candidate.experience >= 5 && (
                  <span className={`px-2 py-1 rounded-full text-xs font-medium ${getExperienceColor(candidate.experience)}`}>
                    Experienced
                  </span>
                )}
              </div>

              {candidate.skills && candidate.skills.length > 0 && (
                <div>
                  <p className="text-xs font-medium text-secondary-700 mb-1">Skills:</p>
                  <div className="flex flex-wrap gap-1">
                    {candidate.skills.slice(0, 5).map((skill: string, skillIndex: number) => (
                      <span
                        key={skillIndex}
                        className="px-2 py-1 bg-secondary-100 text-secondary-700 text-xs rounded"
                      >
                        {skill}
                      </span>
                    ))}
                    {candidate.skills.length > 5 && (
                      <span className="px-2 py-1 bg-secondary-200 text-secondary-600 text-xs rounded">
                        +{candidate.skills.length - 5} more
                      </span>
                    )}
                  </div>
                </div>
              )}
            </div>

            {selectedCandidates.find(c => c.id === candidate.id) && (
              <div className="absolute top-2 right-2">
                <CheckCircle className="w-6 h-6 text-primary-600" />
              </div>
            )}
          </motion.div>
        ))}
      </div>

      {/* Statistics */}
      <div className="bg-white rounded-lg border border-secondary-200 p-6 mb-8">
        <div className="grid grid-cols-1 md:grid-cols-4 gap-6">
          <div className="text-center">
            <div className="text-2xl font-bold text-primary-600">
              {candidates.length}
            </div>
            <div className="text-sm text-secondary-600">Total Candidates</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-green-600">
              {candidates.filter(c => formatScore(c.score) >= 80).length}
            </div>
            <div className="text-sm text-secondary-600">High Score (80%+)</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-blue-600">
              {candidates.filter(c => c.experience >= 5).length}
            </div>
            <div className="text-sm text-secondary-600">Experienced (5+ years)</div>
          </div>
          
          <div className="text-center">
            <div className="text-2xl font-bold text-purple-600">
              {selectedCandidates.length}
            </div>
            <div className="text-sm text-secondary-600">Selected</div>
          </div>
        </div>
      </div>

      {/* Proceed Button */}
      <div className="flex justify-center">
        <button
          onClick={handleProceed}
          disabled={isProcessing || selectedCandidates.length === 0}
          className="btn-primary flex items-center space-x-2"
        >
          {isProcessing ? (
            <>
              <div className="loading-spinner" />
              <span>Processing...</span>
            </>
          ) : (
            <>
              <Star className="w-5 h-5" />
              <span>Proceed with {selectedCandidates.length} Candidates</span>
            </>
          )}
        </button>
      </div>
    </motion.div>
  )
} 