# Travel Agent Web UI

Professional web interface for the Travel Agent Chat API built with Express, Tabler, and vanilla JavaScript.

## Features

- 🎨 Clean, professional UI using Tabler template
- 💬 Real-time chat interface with AI travel agent
- 📊 Live metadata display (function calls, model info)
- 💾 Automatic session management with localStorage
- 🔄 Loading indicators
- 🎯 Business-friendly indigo blue and white color scheme
- 📱 Responsive design

## Quick Start

### 1. Install Dependencies

```bash
cd end-to-end\web-ui
npm install
```

### 2. Configure Environment

The `.env` file is already configured with:
- Port: 8002
- API URL: http://localhost:8001

### 3. Start the Server

```bash
npm start
```

Or with auto-reload during development:

```bash
npm run dev
```

### 4. Open in Browser

Navigate to: **http://localhost:8002**

## Project Structure

```
web-ui/
├── public/
│   ├── css/
│   │   └── style.css          # Custom styles
│   ├── js/
│   │   └── chat.js            # Chat functionality
│   └── index.html             # Main page
├── server.js                  # Express server
├── package.json              # Dependencies
├── .env                      # Configuration
└── README.md                 # This file
```

## Usage

1. **Start Conversation**: Type your message and press Enter or click Send
2. **View Metadata**: Check the sidebar for function calls and AI metadata
3. **Clear Chat**: Click "Clear Chat" to start a new session
4. **Auto-Save**: Your session is automatically saved to browser storage

## Features in Detail

### Chat Interface
- User and assistant message bubbles
- Timestamps for each message
- Smooth animations
- Auto-scroll to latest message

### Metadata Display
- Model information
- Message count
- Function calls with icons
- Finish reason
- Error messages (if any)

### Session Management
- Auto-generates session ID on first message
- Saves to localStorage
- Persists across page refreshes
- Easy session clearing

## API Integration

Connects to Travel Agent Chat API at `http://localhost:8001`

Endpoints used:
- `POST /chat` - Send messages

## Technologies

- **Backend**: Node.js, Express
- **Frontend**: HTML5, CSS3, JavaScript (ES6+)
- **UI Framework**: Tabler (Bootstrap-based)
- **Icons**: Tabler Icons
- **Storage**: localStorage

## Color Scheme

- **Primary**: Indigo Blue (#4263eb)
- **Background**: White and light gray
- **Professional business-friendly design

## Requirements

- Node.js 14+ 
- Travel Agent Chat API running on port 8001

## Development

```bash
# Install nodemon for development
npm install

# Run with auto-reload
npm run dev
```

## License

MIT

---

**Version:** 1.0.0  
**Author:** Ramkumar & Training Team
