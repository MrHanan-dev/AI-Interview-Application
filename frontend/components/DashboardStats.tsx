'use client';

import { motion } from 'framer-motion';
import { IconType } from '@heroicons/react/24/outline';

interface DashboardStatsProps {
  name: string;
  value: number | string;
  icon: IconType;
  color: string;
  change: string;
  changeType: 'positive' | 'negative';
}

export default function DashboardStats({
  name,
  value,
  icon: Icon,
  color,
  change,
  changeType,
}: DashboardStatsProps) {
  return (
    <motion.div
      whileHover={{ scale: 1.02 }}
      className="card hover:shadow-md transition-shadow duration-200"
    >
      <div className="flex items-center justify-between">
        <div className="flex-1">
          <div className="flex items-center">
            <div className={`p-2 rounded-lg ${color}`}>
              <Icon className="h-6 w-6 text-white" />
            </div>
            <div className="ml-4">
              <p className="text-sm font-medium text-gray-600">{name}</p>
              <p className="text-2xl font-bold text-gray-900">{value}</p>
            </div>
          </div>
        </div>
        <div className="text-right">
          <span
            className={`inline-flex items-center px-2.5 py-0.5 rounded-full text-xs font-medium ${
              changeType === 'positive'
                ? 'bg-success-100 text-success-800'
                : 'bg-danger-100 text-danger-800'
            }`}
          >
            {change}
          </span>
        </div>
      </div>
    </motion.div>
  );
} 