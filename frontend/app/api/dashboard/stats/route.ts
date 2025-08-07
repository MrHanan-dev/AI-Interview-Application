import { NextRequest, NextResponse } from 'next/server';

const BACKEND_URL = process.env.BACKEND_URL || 'http://localhost:8000';

export async function GET(request: NextRequest) {
  try {
    const response = await fetch(`${BACKEND_URL}/api/v1/dashboard/stats`);
    
    if (!response.ok) {
      throw new Error(`Backend responded with status: ${response.status}`);
    }
    
    const data = await response.json();
    
    return NextResponse.json(data);
  } catch (error) {
    console.error('Error fetching dashboard stats:', error);
    
    // Return mock data if backend is not available
    return NextResponse.json({
      totalJobs: 12,
      totalCandidates: 45,
      completedInterviews: 28,
      pendingInterviews: 8,
      topCandidates: 15,
      averageScore: 78.5
    });
  }
} 