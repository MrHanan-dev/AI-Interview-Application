# AI Interview System - Frontend

A modern, responsive Next.js dashboard for the AI Interview System with real-time analytics and interactive components.

## Features

- **Modern UI/UX**: Built with Tailwind CSS and Framer Motion for smooth animations
- **Real-time Analytics**: Interactive charts and statistics using Recharts
- **File Upload**: Drag-and-drop functionality for job descriptions and CVs
- **Responsive Design**: Works seamlessly on desktop, tablet, and mobile
- **TypeScript**: Full type safety and better development experience
- **Real-time Updates**: Live dashboard with interview progress tracking

## Tech Stack

- **Next.js 14**: React framework with App Router
- **TypeScript**: Type-safe development
- **Tailwind CSS**: Utility-first CSS framework
- **Framer Motion**: Animation library
- **Recharts**: Chart library for analytics
- **React Hook Form**: Form handling
- **React Dropzone**: File upload functionality
- **React Hot Toast**: Toast notifications
- **Heroicons**: Icon library

## Getting Started

### Prerequisites

- Node.js 18+ 
- npm or yarn
- Backend API running on `http://localhost:8000`

### Installation

1. Navigate to the frontend directory:
```bash
cd frontend
```

2. Install dependencies:
```bash
npm install
# or
yarn install
```

3. Start the development server:
```bash
npm run dev
# or
yarn dev
```

4. Open [http://localhost:3000](http://localhost:3000) in your browser.

## Project Structure

```
frontend/
├── app/                    # Next.js App Router
│   ├── globals.css        # Global styles
│   ├── layout.tsx         # Root layout
│   └── page.tsx           # Dashboard page
├── components/            # Reusable components
│   ├── AnalyticsChart.tsx # Interactive charts
│   ├── CVUpload.tsx       # CV upload component
│   ├── DashboardStats.tsx # Statistics cards
│   ├── JobUpload.tsx      # Job upload component
│   └── RecentInterviews.tsx # Interview list
├── public/               # Static assets
├── package.json          # Dependencies
├── tailwind.config.js    # Tailwind configuration
├── tsconfig.json         # TypeScript configuration
└── next.config.js        # Next.js configuration
```

## Key Components

### Dashboard Stats
Displays key metrics with animated cards showing:
- Total jobs and candidates
- Interview completion rates
- Average scores and success rates

### Analytics Chart
Interactive charts with multiple view options:
- Line charts for trend analysis
- Bar charts for comparison
- Pie charts for distribution

### File Upload Components
- **JobUpload**: Upload job descriptions with drag-and-drop
- **CVUpload**: Bulk CV upload with progress tracking

### Recent Interviews
Real-time list of interview sessions with:
- Status indicators
- Performance metrics
- Quick access to details

## API Integration

The frontend communicates with the backend API through:
- `/api/cv-analysis/*` - CV and job description endpoints
- `/api/interviews/*` - Interview management
- `/api/dashboard/*` - Dashboard statistics

## Development

### Adding New Components

1. Create a new component in `components/`
2. Use TypeScript interfaces for props
3. Add animations with Framer Motion
4. Follow the existing styling patterns

### Styling Guidelines

- Use Tailwind CSS utility classes
- Follow the color scheme defined in `tailwind.config.js`
- Use the custom component classes from `globals.css`
- Maintain responsive design principles

### State Management

- Use React hooks for local state
- Fetch data from API endpoints
- Implement loading states and error handling
- Use toast notifications for user feedback

## Building for Production

```bash
npm run build
npm start
```

## Environment Variables

Create a `.env.local` file in the frontend directory:

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_APP_NAME=AI Interview System
```

## Contributing

1. Follow TypeScript best practices
2. Add proper error handling
3. Include loading states
4. Test responsive design
5. Add proper accessibility attributes

## Troubleshooting

### Common Issues

1. **API Connection Error**: Ensure backend is running on port 8000
2. **Build Errors**: Check TypeScript types and imports
3. **Styling Issues**: Verify Tailwind CSS configuration
4. **Performance**: Optimize images and bundle size

### Development Tips

- Use React DevTools for debugging
- Monitor network requests in browser dev tools
- Check console for TypeScript errors
- Test on different screen sizes 