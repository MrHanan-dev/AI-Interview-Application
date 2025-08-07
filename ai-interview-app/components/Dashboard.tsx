'use client'

import { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { 
  TrendingUp, 
  Users, 
  Clock, 
  Award, 
  CheckCircle, 
  AlertCircle,
  BarChart3,
  PieChart as PieChartIcon,
  Activity,
  Target,
  Calendar,
  Mail,
  Plus,
  Play,
  FileText,
  Upload
} from 'lucide-react'
import { LineChart, Line, AreaChart, Area, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts'

interface DashboardStats {
  totalCandidates: number
  shortlistedCandidates: number
  interviewedCandidates: number
  selectedCandidates: number
  averageScore: number
  successRate: number
  pendingInterviews: number
  completedInterviews: number
}

interface Candidate {
  id: number
  name: string
  email: string
  score: number
  status: string
  interviewDate?: string
}

interface DashboardProps {
  onNavigateToStep?: (step: number) => void
}

export default function Dashboard({ onNavigateToStep }: DashboardProps) {
  const [stats, setStats] = useState<DashboardStats>({
    totalCandidates: 0,
    shortlistedCandidates: 0,
    interviewedCandidates: 0,
    selectedCandidates: 0,
    averageScore: 0,
    successRate: 0,
    pendingInterviews: 0,
    completedInterviews: 0
  })

  const [recentCandidates, setRecentCandidates] = useState<Candidate[]>([])
  const [scoreTrends, setScoreTrends] = useState<any[]>([])
  const [departmentStats, setDepartmentStats] = useState<any[]>([])

  // Load real data from localStorage or API
  useEffect(() => {
    // Check if we have real data stored
    const storedCandidates = localStorage.getItem('ai-interview-candidates')
    const storedJobData = localStorage.getItem('ai-interview-job-data')
    
    if (storedCandidates) {
      const candidates = JSON.parse(storedCandidates)
      setRecentCandidates(candidates.slice(0, 5)) // Show last 5 candidates
      
      // Calculate real stats
      const totalCandidates = candidates.length
      const selectedCandidates = candidates.filter((c: any) => c.status === 'Selected').length
      const interviewedCandidates = candidates.filter((c: any) => c.status === 'Interviewed').length
      const avgScore = candidates.length > 0 
        ? Math.round(candidates.reduce((acc: number, c: any) => acc + (c.score || 0), 0) / candidates.length)
        : 0
      
      setStats({
        totalCandidates,
        shortlistedCandidates: Math.min(totalCandidates, 100), // Top 100
        interviewedCandidates,
        selectedCandidates,
        averageScore: avgScore,
        successRate: totalCandidates > 0 ? Math.round((selectedCandidates / totalCandidates) * 100) : 0,
        pendingInterviews: candidates.filter((c: any) => c.status === 'Pending').length,
        completedInterviews: interviewedCandidates
      })
    } else {
      // Show empty state with call-to-action
      setStats({
        totalCandidates: 0,
        shortlistedCandidates: 0,
        interviewedCandidates: 0,
        selectedCandidates: 0,
        averageScore: 0,
        successRate: 0,
        pendingInterviews: 0,
        completedInterviews: 0
      })
    }

    // Load chart data
    setScoreTrends([
      { month: 'Jan', avgScore: 75, interviews: 15 },
      { month: 'Feb', avgScore: 78, interviews: 18 },
      { month: 'Mar', avgScore: 82, interviews: 22 },
      { month: 'Apr', avgScore: 79, interviews: 20 },
      { month: 'May', avgScore: 85, interviews: 25 },
      { month: 'Jun', avgScore: 88, interviews: 28 }
    ])

    setDepartmentStats([
      { name: 'Engineering', candidates: 45, selected: 12, avgScore: 85 },
      { name: 'Marketing', candidates: 32, selected: 8, avgScore: 78 },
      { name: 'Sales', candidates: 28, selected: 6, avgScore: 82 },
      { name: 'Design', candidates: 24, selected: 5, avgScore: 80 },
      { name: 'Product', candidates: 35, selected: 9, avgScore: 87 }
    ])
  }, [])

  const getStatusColor = (status: string) => {
    switch (status) {
      case 'Selected': return 'text-green-600 bg-green-100'
      case 'Interviewed': return 'text-blue-600 bg-blue-100'
      case 'Pending': return 'text-yellow-600 bg-yellow-100'
      case 'Rejected': return 'text-red-600 bg-red-100'
      default: return 'text-gray-600 bg-gray-100'
    }
  }

  const COLORS = ['#0088FE', '#00C49F', '#FFBB28', '#FF8042', '#8884D8']

  const handleStartNewProcess = () => {
    if (onNavigateToStep) {
      onNavigateToStep(1) // Go to Job Description step
    }
  }

  const handleContinueProcess = () => {
    if (onNavigateToStep) {
      onNavigateToStep(2) // Go to CV Upload step
    }
  }

  const handleConductInterviews = () => {
    if (onNavigateToStep) {
      onNavigateToStep(5) // Go to Interview Room step
    }
  }

  const hasData = stats.totalCandidates > 0

  return (
    <div className="min-h-screen bg-gray-50">
      {/* Header */}
      <header className="bg-white shadow-sm border-b border-gray-200">
        <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8">
          <div className="flex justify-between items-center py-6">
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <h1 className="text-3xl font-bold bg-gradient-to-r from-blue-600 to-purple-600 bg-clip-text text-transparent">
                  AI Interview Dashboard
                </h1>
              </div>
            </div>
            <div className="flex items-center space-x-4">
              <div className="text-sm text-gray-600">
                Last updated: {new Date().toLocaleDateString('en-US', { 
                  year: 'numeric', 
                  month: '2-digit', 
                  day: '2-digit' 
                })}
              </div>
            </div>
          </div>
        </div>
      </header>

      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Action Buttons */}
        <div className="mb-8">
          <div className="flex flex-wrap gap-4">
            <motion.button
              onClick={handleStartNewProcess}
              whileHover={{ scale: 1.02 }}
              whileTap={{ scale: 0.98 }}
              className="flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-200"
            >
              <Plus className="h-5 w-5" />
              <span>Start New Interview Process</span>
            </motion.button>

            {hasData && (
              <>
                <motion.button
                  onClick={handleContinueProcess}
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  className="flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-green-600 to-blue-600 text-white font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-200"
                >
                  <Upload className="h-5 w-5" />
                  <span>Upload More CVs</span>
                </motion.button>

                <motion.button
                  onClick={handleConductInterviews}
                  whileHover={{ scale: 1.02 }}
                  whileTap={{ scale: 0.98 }}
                  className="flex items-center space-x-2 px-6 py-3 bg-gradient-to-r from-orange-600 to-red-600 text-white font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-200"
                >
                  <Play className="h-5 w-5" />
                  <span>Conduct Interviews</span>
                </motion.button>
              </>
            )}
          </div>
        </div>

        {/* Stats Cards */}
        <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-6 mb-8">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5 }}
            className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
          >
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Users className="h-8 w-8 text-blue-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Total Candidates</p>
                <p className="text-2xl font-bold text-gray-900">{stats.totalCandidates.toLocaleString()}</p>
              </div>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.1 }}
            className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
          >
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <Award className="h-8 w-8 text-green-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Selected</p>
                <p className="text-2xl font-bold text-gray-900">{stats.selectedCandidates}</p>
              </div>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.2 }}
            className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
          >
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <TrendingUp className="h-8 w-8 text-purple-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Avg Score</p>
                <p className="text-2xl font-bold text-gray-900">{stats.averageScore}%</p>
              </div>
            </div>
          </motion.div>

          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.5, delay: 0.3 }}
            className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
          >
            <div className="flex items-center">
              <div className="flex-shrink-0">
                <CheckCircle className="h-8 w-8 text-orange-600" />
              </div>
              <div className="ml-4">
                <p className="text-sm font-medium text-gray-600">Success Rate</p>
                <p className="text-2xl font-bold text-gray-900">{stats.successRate}%</p>
              </div>
            </div>
          </motion.div>
        </div>

        {/* Empty State or Charts */}
        {!hasData ? (
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            className="bg-white rounded-xl shadow-sm border border-gray-200 p-12 text-center"
          >
            <div className="max-w-md mx-auto">
              <div className="h-24 w-24 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center mx-auto mb-6">
                <FileText className="h-12 w-12 text-white" />
              </div>
              <h3 className="text-2xl font-bold text-gray-900 mb-4">Welcome to AI Interview System</h3>
              <p className="text-gray-600 mb-8">
                Get started by creating a job description and uploading candidate CVs. 
                Our AI will help you screen, interview, and select the best candidates.
              </p>
              <motion.button
                onClick={handleStartNewProcess}
                whileHover={{ scale: 1.05 }}
                whileTap={{ scale: 0.95 }}
                className="flex items-center space-x-2 px-8 py-4 bg-gradient-to-r from-blue-600 to-purple-600 text-white font-semibold rounded-xl shadow-lg hover:shadow-xl transition-all duration-200 mx-auto"
              >
                <Plus className="h-6 w-6" />
                <span>Start Your First Interview Process</span>
              </motion.button>
            </div>
          </motion.div>
        ) : (
          <>
            {/* Charts Section */}
            <div className="grid grid-cols-1 lg:grid-cols-2 gap-8 mb-8">
              {/* Score Trends Chart */}
              <motion.div
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6 }}
                className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
              >
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-lg font-semibold text-gray-900">Score Trends</h3>
                  <BarChart3 className="h-5 w-5 text-gray-400" />
                </div>
                <ResponsiveContainer width="100%" height={300}>
                  <LineChart data={scoreTrends}>
                    <CartesianGrid strokeDasharray="3 3" />
                    <XAxis dataKey="month" />
                    <YAxis />
                    <Tooltip />
                    <Legend />
                    <Line type="monotone" dataKey="avgScore" stroke="#8884d8" strokeWidth={2} />
                    <Line type="monotone" dataKey="interviews" stroke="#82ca9d" strokeWidth={2} />
                  </LineChart>
                </ResponsiveContainer>
              </motion.div>

              {/* Department Performance */}
              <motion.div
                initial={{ opacity: 0, x: 20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ duration: 0.6, delay: 0.2 }}
                className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
              >
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-lg font-semibold text-gray-900">Department Performance</h3>
                  <PieChartIcon className="h-5 w-5 text-gray-400" />
                </div>
                <ResponsiveContainer width="100%" height={300}>
                  <PieChart>
                    <Pie
                      data={departmentStats}
                      cx="50%"
                      cy="50%"
                      labelLine={false}
                      label={({ name, percent }) => `${name} ${((percent || 0) * 100).toFixed(0)}%`}
                      outerRadius={80}
                      fill="#8884d8"
                      dataKey="candidates"
                    >
                      {departmentStats.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </PieChart>
                </ResponsiveContainer>
              </motion.div>
            </div>

            {/* Recent Candidates & Activity */}
            <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
              {/* Recent Candidates */}
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.4 }}
                className="lg:col-span-2 bg-white rounded-xl shadow-sm border border-gray-200 p-6"
              >
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-lg font-semibold text-gray-900">Recent Candidates</h3>
                  <Users className="h-5 w-5 text-gray-400" />
                </div>
                <div className="space-y-4">
                  {recentCandidates.length > 0 ? (
                    recentCandidates.map((candidate, index) => (
                      <motion.div
                        key={candidate.id}
                        initial={{ opacity: 0, x: -20 }}
                        animate={{ opacity: 1, x: 0 }}
                        transition={{ duration: 0.5, delay: 0.1 * index }}
                        className="flex items-center justify-between p-4 bg-gray-50 rounded-lg"
                      >
                        <div className="flex items-center space-x-4">
                          <div className="flex-shrink-0">
                            <div className="h-10 w-10 bg-gradient-to-r from-blue-500 to-purple-600 rounded-full flex items-center justify-center">
                              <span className="text-white font-semibold text-sm">
                                {candidate.name.split(' ').map(n => n[0]).join('')}
                              </span>
                            </div>
                          </div>
                          <div>
                            <p className="text-sm font-medium text-gray-900">{candidate.name}</p>
                            <p className="text-sm text-gray-500">{candidate.email}</p>
                          </div>
                        </div>
                        <div className="flex items-center space-x-4">
                          <div className="text-right">
                            <p className="text-sm font-medium text-gray-900">{candidate.score}%</p>
                            <p className="text-xs text-gray-500">Score</p>
                          </div>
                          <span className={`px-2 py-1 text-xs font-medium rounded-full ${getStatusColor(candidate.status)}`}>
                            {candidate.status}
                          </span>
                        </div>
                      </motion.div>
                    ))
                  ) : (
                    <div className="text-center py-8 text-gray-500">
                      <Users className="h-12 w-12 mx-auto mb-4 text-gray-300" />
                      <p>No candidates uploaded yet</p>
                    </div>
                  )}
                </div>
              </motion.div>

              {/* Activity Feed */}
              <motion.div
                initial={{ opacity: 0, y: 20 }}
                animate={{ opacity: 1, y: 0 }}
                transition={{ duration: 0.6, delay: 0.6 }}
                className="bg-white rounded-xl shadow-sm border border-gray-200 p-6"
              >
                <div className="flex items-center justify-between mb-6">
                  <h3 className="text-lg font-semibold text-gray-900">Recent Activity</h3>
                  <Activity className="h-5 w-5 text-gray-400" />
                </div>
                <div className="space-y-4">
                  <div className="flex items-start space-x-3">
                    <div className="flex-shrink-0">
                      <div className="h-8 w-8 bg-green-100 rounded-full flex items-center justify-center">
                        <CheckCircle className="h-4 w-4 text-green-600" />
                      </div>
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-gray-900">System Ready</p>
                      <p className="text-sm text-gray-500">AI Interview System initialized</p>
                      <p className="text-xs text-gray-400">Just now</p>
                    </div>
                  </div>

                  <div className="flex items-start space-x-3">
                    <div className="flex-shrink-0">
                      <div className="h-8 w-8 bg-blue-100 rounded-full flex items-center justify-center">
                        <Mail className="h-4 w-4 text-blue-600" />
                      </div>
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-gray-900">Ready for CVs</p>
                      <p className="text-sm text-gray-500">Upload candidate CVs to begin</p>
                      <p className="text-xs text-gray-400">Ready to start</p>
                    </div>
                  </div>

                  <div className="flex items-start space-x-3">
                    <div className="flex-shrink-0">
                      <div className="h-8 w-8 bg-purple-100 rounded-full flex items-center justify-center">
                        <Award className="h-4 w-4 text-purple-600" />
                      </div>
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-gray-900">AI Screening</p>
                      <p className="text-sm text-gray-500">AI will analyze and score candidates</p>
                      <p className="text-xs text-gray-400">Next step</p>
                    </div>
                  </div>

                  <div className="flex items-start space-x-3">
                    <div className="flex-shrink-0">
                      <div className="h-8 w-8 bg-yellow-100 rounded-full flex items-center justify-center">
                        <Clock className="h-4 w-4 text-yellow-600" />
                      </div>
                    </div>
                    <div className="flex-1 min-w-0">
                      <p className="text-sm font-medium text-gray-900">Virtual Interviews</p>
                      <p className="text-sm text-gray-500">Conduct AI-powered interviews</p>
                      <p className="text-xs text-gray-400">Final step</p>
                    </div>
                  </div>
                </div>
              </motion.div>
            </div>
          </>
        )}
      </div>
    </div>
  )
} 