const express = require('express');
const { google } = require('googleapis');
const dotenv = require('dotenv');
const open = require('open');

// Load environment variables
dotenv.config();

const app = express();
const PORT = process.env.PORT || 3000;

// Configure Google OAuth 2.0
const oauth2Client = new google.auth.OAuth2(
  process.env.CLIENT_ID,
  process.env.CLIENT_SECRET,
  process.env.REDIRECT_URI
);

// Scopes required for Google Calendar and Meet
const SCOPES = [
  'https://www.googleapis.com/auth/calendar',
  'https://www.googleapis.com/auth/calendar.events'
];

// Store tokens (in production, use a database)
let tokens = null;

app.use(express.json());
app.use(express.urlencoded({ extended: true }));

// Serve static HTML
app.get('/', (req, res) => {
  res.send(`
    <!DOCTYPE html>
    <html>
    <head>
      <title>Google Meet Integration - AI Interview System</title>
      <style>
        body { font-family: Arial, sans-serif; max-width: 800px; margin: 0 auto; padding: 20px; }
        .container { background: #f5f5f5; padding: 20px; border-radius: 8px; margin: 20px 0; }
        .btn { background: #4285f4; color: white; padding: 12px 24px; text-decoration: none; border-radius: 4px; display: inline-block; margin: 10px 5px; }
        .meeting-link { background: #34a853; color: white; padding: 15px; border-radius: 4px; margin: 10px 0; word-break: break-all; }
        .error { background: #ea4335; color: white; padding: 15px; border-radius: 4px; margin: 10px 0; }
        .success { background: #34a853; color: white; padding: 15px; border-radius: 4px; margin: 10px 0; }
      </style>
    </head>
    <body>
      <h1>🎯 Google Meet Integration</h1>
      <h2>AI Interview System - Real Meeting Creation</h2>
      
      <div class="container">
        <h3>Step 1: Authenticate with Google</h3>
        <p>Click the button below to authenticate with Google and create real meetings:</p>
        <a href="/auth" class="btn">🔐 Authenticate with Google</a>
      </div>

      <div class="container">
        <h3>Step 2: Create Interview Meeting</h3>
        <form action="/create-meeting" method="POST">
          <p><strong>Candidate Name:</strong></p>
          <input type="text" name="candidateName" placeholder="John Doe" required style="width: 100%; padding: 8px; margin: 5px 0;">
          
          <p><strong>Job Title:</strong></p>
          <input type="text" name="jobTitle" placeholder="Software Engineer" required style="width: 100%; padding: 8px; margin: 5px 0;">
          
          <p><strong>Interview Date:</strong></p>
          <input type="date" name="interviewDate" required style="width: 100%; padding: 8px; margin: 5px 0;">
          
          <p><strong>Interview Time:</strong></p>
          <input type="time" name="interviewTime" required style="width: 100%; padding: 8px; margin: 5px 0;">
          
          <p><strong>Duration (minutes):</strong></p>
          <input type="number" name="duration" value="30" min="15" max="120" style="width: 100%; padding: 8px; margin: 5px 0;">
          
          <br>
          <button type="submit" class="btn">🎥 Create Google Meet</button>
        </form>
      </div>

      <div class="container">
        <h3>Step 3: Meeting Status</h3>
        <div id="meetingStatus">
          <p>No meeting created yet. Please authenticate and create a meeting.</p>
        </div>
      </div>

      <script>
        const urlParams = new URLSearchParams(window.location.search);
        const meetingUrl = urlParams.get('meetingUrl');
        const error = urlParams.get('error');
        
        if (meetingUrl) {
          document.getElementById('meetingStatus').innerHTML = 
            '<div class="success">✅ Meeting Created Successfully!</div>' +
            '<div class="meeting-link">🎥 <strong>Google Meet Link:</strong><br>' +
            '<a href="' + meetingUrl + '" target="_blank" style="color: white;">' + meetingUrl + '</a></div>';
        }
        
        if (error) {
          document.getElementById('meetingStatus').innerHTML = 
            '<div class="error">❌ Error: ' + error + '</div>';
        }
      </script>
    </body>
    </html>
  `);
});

// Start OAuth flow
app.get('/auth', async (req, res) => {
  try {
    const authUrl = oauth2Client.generateAuthUrl({
      access_type: 'offline',
      scope: SCOPES,
      prompt: 'consent'
    });
    
    console.log('🔐 Starting Google OAuth authentication...');
    res.redirect(authUrl);
  } catch (error) {
    console.error('❌ OAuth error:', error);
    res.redirect('/?error=Authentication failed');
  }
});

// OAuth callback
app.get('/oauth2callback', async (req, res) => {
  try {
    const { code } = req.query;
    
    if (!code) {
      throw new Error('No authorization code received');
    }
    
    console.log('🔄 Exchanging authorization code for tokens...');
    
    const { tokens: authTokens } = await oauth2Client.getToken(code);
    tokens = authTokens;
    oauth2Client.setCredentials(tokens);
    
    console.log('✅ Authentication successful!');
    res.redirect('/?success=Authenticated successfully');
    
  } catch (error) {
    console.error('❌ Token exchange error:', error);
    res.redirect('/?error=Token exchange failed');
  }
});

// Create Google Meet meeting
app.post('/create-meeting', async (req, res) => {
  try {
    if (!tokens) {
      return res.status(401).json({ error: 'Please authenticate with Google first' });
    }
    
    const { candidateName, jobTitle, interviewDate, interviewTime, duration } = req.body;
    
    if (!candidateName || !jobTitle || !interviewDate || !interviewTime) {
      return res.status(400).json({ error: 'Please fill in all required fields' });
    }
    
    console.log('🎥 Creating Google Meet meeting...');
    console.log('📅 Meeting details:', { candidateName, jobTitle, interviewDate, interviewTime, duration });
    
    // Create calendar service
    const calendar = google.calendar({ version: 'v3', auth: oauth2Client });
    
    // Parse date and time
    const meetingDateTime = new Date(`${interviewDate}T${interviewTime}`);
    const endDateTime = new Date(meetingDateTime.getTime() + (parseInt(duration) * 60000));
    
    // Create calendar event with Google Meet
    const event = {
      summary: `Interview: ${candidateName} - ${jobTitle}`,
      description: `AI Interview System - Interview with ${candidateName} for ${jobTitle} position`,
      start: {
        dateTime: meetingDateTime.toISOString(),
        timeZone: 'UTC',
      },
      end: {
        dateTime: endDateTime.toISOString(),
        timeZone: 'UTC',
      },
      attendees: [
        {
          email: 'candidate@example.com',
          displayName: candidateName
        }
      ],
      conferenceData: {
        createRequest: {
          requestId: `meeting_${Date.now()}`,
          conferenceSolutionKey: {
            type: 'hangoutsMeet'
          }
        }
      },
      reminders: {
        useDefault: false,
        overrides: [
          { method: 'email', minutes: 24 * 60 },
          { method: 'popup', minutes: 10 },
        ],
      },
    };
    
    console.log('📅 Creating calendar event with Google Meet...');
    
    const createdEvent = await calendar.events.insert({
      calendarId: 'primary',
      resource: event,
      conferenceDataVersion: 1,
      sendUpdates: 'all'
    });
    
    const meetLink = createdEvent.data.conferenceData.entryPoints[0].uri;
    
    console.log('✅ Google Meet created successfully!');
    console.log('🔗 Meet Link:', meetLink);
    
    // Return JSON response for API calls
    res.json({ 
      success: true,
      meetLink: meetLink,
      meetingId: createdEvent.data.id,
      message: 'Google Meet created successfully'
    });
    
  } catch (error) {
    console.error('❌ Meeting creation error:', error);
    res.status(500).json({ error: 'Failed to create meeting: ' + error.message });
  }
});

// Health check endpoint
app.get('/health', (req, res) => {
  res.json({ 
    status: 'healthy', 
    authenticated: !!tokens,
    timestamp: new Date().toISOString()
  });
});

// Start server
app.listen(PORT, async () => {
  console.log(`🚀 Google Meet Integration Server running on http://localhost:${PORT}`);
  console.log('📋 Available endpoints:');
  console.log('   GET  / - Main interface');
  console.log('   GET  /auth - Start OAuth flow');
  console.log('   GET  /oauth2callback - OAuth callback');
  console.log('   POST /create-meeting - Create Google Meet');
  console.log('   GET  /health - Health check');
  
  try {
    await open(`http://localhost:${PORT}`);
    console.log('🌐 Browser opened automatically');
  } catch (error) {
    console.log('⚠️  Could not open browser automatically');
  }
  
  console.log('\n🎯 Next steps:');
  console.log('1. Make sure your .env file has CLIENT_ID and CLIENT_SECRET');
  console.log('2. Click "Authenticate with Google" in the browser');
  console.log('3. Fill in the meeting details and create a real Google Meet');
});

process.on('SIGINT', () => {
  console.log('\n🛑 Shutting down Google Meet Integration Server...');
  process.exit(0);
}); 