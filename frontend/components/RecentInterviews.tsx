'use client';

import { useState, useEffect } from 'react';
import { motion } from 'framer-motion';
import {
  UserIcon,
  ClockIcon,
  CheckCircleIcon,
  XCircleIcon,
  ExclamationTriangleIcon,
  EyeIcon,
} from '@heroicons/react/24/outline';

interface Interview {
  id: string;
  candidateName: string;
  jobTitle: string;
  status: 'completed' | 'in_progress' | 'scheduled' | 'cancelled';
  startTime: string;
  duration: number;
  score: number;
  confidence: number;
  eyeContact: number;
  emotion: string;
}

export default function RecentInterviews() {
  const [interviews, setInterviews] = useState<Interview[]>([]);
  const [loading, setLoading] = useState(true);

  useEffect(() => {
    // Fetch recent interviews
    const fetchInterviews = async () => {
      try {
        const response = await fetch('/api/interviews/recent');
        const data = await response.json();
        setInterviews(data);
      } catch (error) {
        console.error('Error fetching interviews:', error);
        // Mock data for demonstration
        setInterviews([
          {
            id: '1',
            candidateName: 'Sarah Johnson',
            jobTitle: 'Senior Software Engineer',
            status: 'completed',
            startTime: '2024-01-15T10:00:00Z',
            duration: 45,
            score: 92,
            confidence: 88,
            eyeContact: 85,
            emotion: 'confident',
          },
          {
            id: '2',
            candidateName: 'Michael Chen',
            jobTitle: 'Data Scientist',
            status: 'in_progress',
            startTime: '2024-01-15T14:30:00Z',
            duration: 32,
            score: 78,
            confidence: 72,
            eyeContact: 68,
            emotion: 'nervous',
          },
          {
            id: '3',
            candidateName: 'Emily Rodriguez',
            jobTitle: 'Product Manager',
            status: 'scheduled',
            startTime: '2024-01-16T09:00:00Z',
            duration: 0,
            score: 0,
            confidence: 0,
            eyeContact: 0,
            emotion: 'neutral',
          },
        ]);
      } finally {
        setLoading(false);
      }
    };

    fetchInterviews();
  }, []);

  const getStatusColor = (status: Interview['status']) => {
    switch (status) {
      case 'completed':
        return 'text-success-600 bg-success-100';
      case 'in_progress':
        return 'text-warning-600 bg-warning-100';
      case 'scheduled':
        return 'text-primary-600 bg-primary-100';
      case 'cancelled':
        return 'text-danger-600 bg-danger-100';
      default:
        return 'text-gray-600 bg-gray-100';
    }
  };

  const getStatusIcon = (status: Interview['status']) => {
    switch (status) {
      case 'completed':
        return CheckCircleIcon;
      case 'in_progress':
        return ClockIcon;
      case 'scheduled':
        return ClockIcon;
      case 'cancelled':
        return XCircleIcon;
      default:
        return ClockIcon;
    }
  };

  const getEmotionColor = (emotion: string) => {
    switch (emotion.toLowerCase()) {
      case 'confident':
        return 'text-success-600';
      case 'nervous':
        return 'text-warning-600';
      case 'neutral':
        return 'text-gray-600';
      case 'excited':
        return 'text-primary-600';
      default:
        return 'text-gray-600';
    }
  };

  const formatDuration = (minutes: number) => {
    if (minutes === 0) return 'Not started';
    const hours = Math.floor(minutes / 60);
    const mins = minutes % 60;
    return hours > 0 ? `${hours}h ${mins}m` : `${mins}m`;
  };

  const formatTime = (dateString: string) => {
    return new Date(dateString).toLocaleString();
  };

  if (loading) {
    return (
      <div className="flex items-center justify-center h-32">
        <div className="animate-spin rounded-full h-8 w-8 border-b-2 border-primary-600"></div>
      </div>
    );
  }

  return (
    <div className="space-y-4">
      {interviews.map((interview, index) => {
        const StatusIcon = getStatusIcon(interview.status);
        
        return (
          <motion.div
            key={interview.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
            className="border border-gray-200 rounded-lg p-4 hover:shadow-md transition-shadow"
          >
            <div className="flex items-start justify-between">
              <div className="flex-1">
                <div className="flex items-center space-x-3 mb-2">
                  <div className="w-8 h-8 bg-primary-100 rounded-full flex items-center justify-center">
                    <UserIcon className="h-4 w-4 text-primary-600" />
                  </div>
                  <div>
                    <h3 className="text-sm font-medium text-gray-900">
                      {interview.candidateName}
                    </h3>
                    <p className="text-xs text-gray-500">{interview.jobTitle}</p>
                  </div>
                </div>

                <div className="grid grid-cols-2 gap-4 text-xs">
                  <div>
                    <span className="text-gray-500">Start Time:</span>
                    <p className="font-medium">{formatTime(interview.startTime)}</p>
                  </div>
                  <div>
                    <span className="text-gray-500">Duration:</span>
                    <p className="font-medium">{formatDuration(interview.duration)}</p>
                  </div>
                  {interview.status === 'completed' && (
                    <>
                      <div>
                        <span className="text-gray-500">Score:</span>
                        <p className="font-medium text-success-600">
                          {interview.score}%
                        </p>
                      </div>
                      <div>
                        <span className="text-gray-500">Confidence:</span>
                        <p className="font-medium text-primary-600">
                          {interview.confidence}%
                        </p>
                      </div>
                    </>
                  )}
                </div>

                {interview.status === 'completed' && (
                  <div className="mt-3 flex items-center space-x-4 text-xs">
                    <div className="flex items-center space-x-1">
                      <EyeIcon className="h-3 w-3 text-gray-400" />
                      <span className="text-gray-500">Eye Contact:</span>
                      <span className="font-medium">{interview.eyeContact}%</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <span className="text-gray-500">Emotion:</span>
                      <span className={`font-medium ${getEmotionColor(interview.emotion)}`}>
                        {interview.emotion}
                      </span>
                    </div>
                  </div>
                )}
              </div>

              <div className="flex flex-col items-end space-y-2">
                <span
                  className={`inline-flex items-center px-2 py-1 rounded-full text-xs font-medium ${getStatusColor(
                    interview.status
                  )}`}
                >
                  <StatusIcon className="h-3 w-3 mr-1" />
                  {interview.status.replace('_', ' ')}
                </span>

                {interview.status === 'completed' && (
                  <button className="text-xs text-primary-600 hover:text-primary-700 font-medium">
                    View Details
                  </button>
                )}
              </div>
            </div>
          </motion.div>
        );
      })}

      {interviews.length === 0 && (
        <div className="text-center py-8 text-gray-500">
          <UserIcon className="mx-auto h-12 w-12 text-gray-300 mb-4" />
          <p>No recent interviews found</p>
        </div>
      )}
    </div>
  );
} 