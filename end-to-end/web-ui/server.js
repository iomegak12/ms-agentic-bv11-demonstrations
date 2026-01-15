/**
 * Express server for Travel Agent Chat Web UI
 * Serves static files and provides simple web interface
 */

const express = require('express');
const path = require('path');
require('dotenv').config();

const app = express();
const PORT = process.env.PORT || 8002;
const API_URL = process.env.API_URL || 'http://localhost:8001';

// Serve static files
app.use(express.static(path.join(__dirname, 'public')));

// API proxy endpoint (optional - for CORS handling if needed)
app.get('/api/config', (req, res) => {
    res.json({
        apiUrl: API_URL
    });
});

// Health check
app.get('/health', (req, res) => {
    res.json({
        status: 'healthy',
        service: 'Travel Agent Web UI',
        version: '1.0.0'
    });
});

// Serve index.html for all other routes (SPA behavior)
app.get('*', (req, res) => {
    res.sendFile(path.join(__dirname, 'public', 'index.html'));
});

// Start server
app.listen(PORT, () => {
    console.log('='.repeat(70));
    console.log(' '.repeat(18) + 'Travel Agent Web UI');
    console.log('='.repeat(70));
    console.log(`Web UI URL:     http://localhost:${PORT}`);
    console.log(`API Backend:    ${API_URL}`);
    console.log(`Environment:    ${process.env.NODE_ENV || 'development'}`);
    console.log('='.repeat(70));
    console.log('\nPress CTRL+C to stop the server\n');
});
