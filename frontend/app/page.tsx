'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import {
  UsersIcon,
  DocumentTextIcon,
  VideoCameraIcon,
  ChartBarIcon,
  ClockIcon,
  CheckCircleIcon,
  XCircleIcon,
  ExclamationTriangleIcon,
} from '@heroicons/react/24/outline';
import DashboardStats from '@/components/DashboardStats';
import RecentInterviews from '@/components/RecentInterviews';
import AnalyticsChart from '@/components/AnalyticsChart';
import JobUpload from '@/components/JobUpload';
import CVUpload from '@/components/CVUpload';

interface DashboardData {
  totalJobs: number;
  totalCandidates: number;
  completedInterviews: number;
  pendingInterviews: number;
  topCandidates: number;
  averageScore: number;
}

export default function Dashboard() {
  const [dashboardData, setDashboardData] = useState<DashboardData>({
    totalJobs: 0,
    totalCandidates: 0,
    completedInterviews: 0,
    pendingInterviews: 0,
    topCandidates: 0,
    averageScore: 0,
  });
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch dashboard data
    const fetchDashboardData = async () => {
      try {
        const response = await fetch('/api/dashboard/stats');
        const data = await response.json();
        setDashboardData(data);
      } catch (error) {
        console.error('Error fetching dashboard data:', error);
      } finally {
        setLoading(false);
      }
    };

    fetchDashboardData();
  }, []);

  const stats = [
    {
      name: 'Total Jobs',
      value: dashboardData.totalJobs,
      icon: DocumentTextIcon,
      color: 'bg-blue-500',
      change: '+12%',
      changeType: 'positive',
    },
    {
      name: 'Total Candidates',
      value: dashboardData.totalCandidates,
      icon: UsersIcon,
      color: 'bg-green-500',
      change: '+8%',
      changeType: 'positive',
    },
    {
      name: 'Completed Interviews',
      value: dashboardData.completedInterviews,
      icon: CheckCircleIcon,
      color: 'bg-success-500',
      change: '+15%',
      changeType: 'positive',
    },
    {
      name: 'Pending Interviews',
      value: dashboardData.pendingInterviews,
      icon: ClockIcon,
      color: 'bg-warning-500',
      change: '-5%',
      changeType: 'negative',
    },
    {
      name: 'Top Candidates',
      value: dashboardData.topCandidates,
      icon: ChartBarIcon,
      color: 'bg-purple-500',
      change: '+20%',
      changeType: 'positive',
    },
    {
      name: 'Average Score',
      value: `${dashboardData.averageScore.toFixed(1)}%`,
      icon: ChartBarIcon,
      color: 'bg-indigo-500',
      change: '+3%',
      changeType: 'positive',
    },
  ];

  if (loading) {
    return (
      <div className="min-h-screen bg-gray-50 flex items-center justify-center">
        <div className="animate-spin rounded-full h-32 w-32 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="min-h-screen bg-gray-50">
      <div className="max-w-7xl mx-auto px-4 sm:px-6 lg:px-8 py-8">
        {/* Header */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          className="mb-8"
        >
          <h1 className="text-3xl font-bold text-gray-900">
            AI Interview Dashboard
          </h1>
          <p className="mt-2 text-gray-600">
            Monitor and manage your AI-powered interview process
          </p>
        </motion.div>

        {/* Stats Grid */}
        <motion.div
          initial={{ opacity: 0, y: 20 }}
          animate={{ opacity: 1, y: 0 }}
          transition={{ delay: 0.1 }}
          className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-3 gap-6 mb-8"
        >
          {stats.map((stat, index) => (
            <DashboardStats key={index} {...stat} />
          ))}
        </motion.div>

        {/* Main Content Grid */}
        <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
          {/* Left Column */}
          <div className="lg:col-span-2 space-y-8">
            {/* Analytics Chart */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.2 }}
              className="card"
            >
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                Interview Analytics
              </h2>
              <AnalyticsChart />
            </motion.div>

            {/* Recent Interviews */}
            <motion.div
              initial={{ opacity: 0, y: 20 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ delay: 0.3 }}
              className="card"
            >
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                Recent Interviews
              </h2>
              <RecentInterviews />
            </motion.div>
          </div>

          {/* Right Column */}
          <div className="space-y-8">
            {/* Job Upload */}
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.4 }}
              className="card"
            >
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                Upload Job Description
              </h2>
              <JobUpload />
            </motion.div>

            {/* CV Upload */}
            <motion.div
              initial={{ opacity: 0, x: 20 }}
              animate={{ opacity: 1, x: 0 }}
              transition={{ delay: 0.5 }}
              className="card"
            >
              <h2 className="text-xl font-semibold text-gray-900 mb-4">
                Upload CVs
              </h2>
              <CVUpload />
            </motion.div>
          </div>
        </div>
      </div>
    </div>
  );
} 