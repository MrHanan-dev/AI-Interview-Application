'use client';

import { useState, useCallback } from 'react';
import { useDropzone } from 'react-dropzone';
import { motion } from 'framer-motion';
import { DocumentTextIcon, CloudArrowUpIcon } from '@heroicons/react/24/outline';
import toast from 'react-hot-toast';

export default function JobUpload() {
  const [uploading, setUploading] = useState(false);
  const [jobTitle, setJobTitle] = useState('');
  const [jobDescription, setJobDescription] = useState('');

  const onDrop = useCallback(async (acceptedFiles: File[]) => {
    if (acceptedFiles.length === 0) return;

    const file = acceptedFiles[0];
    setUploading(true);

    try {
      const formData = new FormData();
      formData.append('job_description', file);
      formData.append('title', jobTitle || file.name);

      const response = await fetch('/api/cv-analysis/upload-job', {
        method: 'POST',
        body: formData,
      });

      if (response.ok) {
        const result = await response.json();
        toast.success('Job description uploaded successfully!');
        setJobTitle('');
        setJobDescription('');
      } else {
        throw new Error('Upload failed');
      }
    } catch (error) {
      toast.error('Failed to upload job description');
      console.error('Upload error:', error);
    } finally {
      setUploading(false);
    }
  }, [jobTitle]);

  const { getRootProps, getInputProps, isDragActive } = useDropzone({
    onDrop,
    accept: {
      'application/pdf': ['.pdf'],
      'application/msword': ['.doc'],
      'application/vnd.openxmlformats-officedocument.wordprocessingml.document': [
        '.docx',
      ],
      'text/plain': ['.txt'],
    },
    multiple: false,
  });

  const handleManualSubmit = async () => {
    if (!jobTitle.trim() || !jobDescription.trim()) {
      toast.error('Please fill in both job title and description');
      return;
    }

    setUploading(true);

    try {
      const response = await fetch('/api/cv-analysis/upload-job', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          title: jobTitle,
          description: jobDescription,
        }),
      });

      if (response.ok) {
        toast.success('Job description submitted successfully!');
        setJobTitle('');
        setJobDescription('');
      } else {
        throw new Error('Submission failed');
      }
    } catch (error) {
      toast.error('Failed to submit job description');
      console.error('Submission error:', error);
    } finally {
      setUploading(false);
    }
  };

  return (
    <div className="space-y-4">
      {/* File Upload */}
      <div
        {...getRootProps()}
        className={`border-2 border-dashed rounded-lg p-6 text-center cursor-pointer transition-colors ${
          isDragActive
            ? 'border-primary-500 bg-primary-50'
            : 'border-gray-300 hover:border-primary-400'
        }`}
      >
        <input {...getInputProps()} />
        <CloudArrowUpIcon className="mx-auto h-12 w-12 text-gray-400" />
        <p className="mt-2 text-sm text-gray-600">
          {isDragActive
            ? 'Drop the job description file here'
            : 'Drag and drop a job description file, or click to select'}
        </p>
        <p className="text-xs text-gray-500 mt-1">
          Supports PDF, DOC, DOCX, and TXT files
        </p>
      </div>

      {/* Manual Input */}
      <div className="space-y-3">
        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Job Title
          </label>
          <input
            type="text"
            value={jobTitle}
            onChange={(e) => setJobTitle(e.target.value)}
            placeholder="e.g., Senior Software Engineer"
            className="input-field"
          />
        </div>

        <div>
          <label className="block text-sm font-medium text-gray-700 mb-1">
            Job Description
          </label>
          <textarea
            value={jobDescription}
            onChange={(e) => setJobDescription(e.target.value)}
            placeholder="Enter the job description..."
            rows={4}
            className="input-field resize-none"
          />
        </div>

        <motion.button
          whileHover={{ scale: 1.02 }}
          whileTap={{ scale: 0.98 }}
          onClick={handleManualSubmit}
          disabled={uploading || (!jobTitle.trim() && !jobDescription.trim())}
          className="btn-primary w-full disabled:opacity-50 disabled:cursor-not-allowed"
        >
          {uploading ? (
            <div className="flex items-center justify-center">
              <div className="animate-spin rounded-full h-4 w-4 border-b-2 border-white mr-2"></div>
              Uploading...
            </div>
          ) : (
            'Submit Job Description'
          )}
        </motion.button>
      </div>

      {/* Upload Progress */}
      {uploading && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="bg-blue-50 border border-blue-200 rounded-md p-3"
        >
          <div className="flex items-center">
            <DocumentTextIcon className="h-5 w-5 text-blue-500 mr-2" />
            <span className="text-sm text-blue-700">
              Processing job description...
            </span>
          </div>
        </motion.div>
      )}
    </div>
  );
} 