'use client';

import { useState } from 'react';
import {
  LineChart,
  Line,
  XAxis,
  YAxis,
  CartesianGrid,
  Tooltip,
  ResponsiveContainer,
  BarChart,
  Bar,
  PieChart,
  Pie,
  Cell,
} from 'recharts';

const data = [
  { name: 'Jan', interviews: 65, completed: 45, score: 78 },
  { name: 'Feb', interviews: 72, completed: 58, score: 82 },
  { name: 'Mar', interviews: 89, completed: 73, score: 85 },
  { name: 'Apr', interviews: 95, completed: 81, score: 88 },
  { name: 'May', interviews: 102, completed: 89, score: 91 },
  { name: 'Jun', interviews: 118, completed: 97, score: 94 },
];

const pieData = [
  { name: 'Completed', value: 67, color: '#22c55e' },
  { name: 'Pending', value: 23, color: '#f59e0b' },
  { name: 'Cancelled', value: 10, color: '#ef4444' },
];

export default function AnalyticsChart() {
  const [chartType, setChartType] = useState<'line' | 'bar' | 'pie'>('line');

  return (
    <div>
      {/* Chart Type Selector */}
      <div className="flex space-x-2 mb-4">
        <button
          onClick={() => setChartType('line')}
          className={`px-3 py-1 rounded-md text-sm font-medium transition-colors ${
            chartType === 'line'
              ? 'bg-primary-600 text-white'
              : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
          }`}
        >
          Line Chart
        </button>
        <button
          onClick={() => setChartType('bar')}
          className={`px-3 py-1 rounded-md text-sm font-medium transition-colors ${
            chartType === 'bar'
              ? 'bg-primary-600 text-white'
              : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
          }`}
        >
          Bar Chart
        </button>
        <button
          onClick={() => setChartType('pie')}
          className={`px-3 py-1 rounded-md text-sm font-medium transition-colors ${
            chartType === 'pie'
              ? 'bg-primary-600 text-white'
              : 'bg-gray-200 text-gray-700 hover:bg-gray-300'
          }`}
        >
          Pie Chart
        </button>
      </div>

      {/* Chart */}
      <div className="h-80">
        <ResponsiveContainer width="100%" height="100%">
          {chartType === 'line' && (
            <LineChart data={data}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Line
                type="monotone"
                dataKey="interviews"
                stroke="#3b82f6"
                strokeWidth={2}
                name="Total Interviews"
              />
              <Line
                type="monotone"
                dataKey="completed"
                stroke="#22c55e"
                strokeWidth={2}
                name="Completed"
              />
              <Line
                type="monotone"
                dataKey="score"
                stroke="#8b5cf6"
                strokeWidth={2}
                name="Average Score"
              />
            </LineChart>
          )}

          {chartType === 'bar' && (
            <BarChart data={data}>
              <CartesianGrid strokeDasharray="3 3" />
              <XAxis dataKey="name" />
              <YAxis />
              <Tooltip />
              <Bar dataKey="interviews" fill="#3b82f6" name="Total Interviews" />
              <Bar dataKey="completed" fill="#22c55e" name="Completed" />
            </BarChart>
          )}

          {chartType === 'pie' && (
            <PieChart>
              <Pie
                data={pieData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) =>
                  `${name} ${(percent * 100).toFixed(0)}%`
                }
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {pieData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={entry.color} />
                ))}
              </Pie>
              <Tooltip />
            </PieChart>
          )}
        </ResponsiveContainer>
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-3 gap-4 mt-6">
        <div className="text-center">
          <div className="text-2xl font-bold text-primary-600">1,247</div>
          <div className="text-sm text-gray-600">Total Interviews</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-success-600">1,089</div>
          <div className="text-sm text-gray-600">Completed</div>
        </div>
        <div className="text-center">
          <div className="text-2xl font-bold text-purple-600">87.3%</div>
          <div className="text-sm text-gray-600">Success Rate</div>
        </div>
      </div>
    </div>
  );
} 