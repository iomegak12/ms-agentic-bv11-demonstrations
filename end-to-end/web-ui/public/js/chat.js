/**
 * Chat functionality for Travel Agent Web UI
 * Handles API communication, session management, and UI updates
 */

// Configuration
const API_URL = 'http://localhost:8001';
const SESSION_STORAGE_KEY = 'tripy_session_id';

// State
let sessionId = null;
let isLoading = false;

// DOM Elements
const chatForm = document.getElementById('chatForm');
const messageInput = document.getElementById('messageInput');
const chatMessages = document.getElementById('chatMessages');
const sendBtn = document.getElementById('sendBtn');
const clearBtn = document.getElementById('clearBtn');
const metadataContent = document.getElementById('metadataContent');
const sessionBadge = document.getElementById('sessionBadge');

// Initialize on page load
document.addEventListener('DOMContentLoaded', () => {
    initializeSession();
    setupEventListeners();
});

/**
 * Initialize or restore session
 */
function initializeSession() {
    // Try to restore session from localStorage
    const storedSessionId = localStorage.getItem(SESSION_STORAGE_KEY);
    if (storedSessionId) {
        sessionId = storedSessionId;
        updateSessionBadge(true);
    }
}

/**
 * Setup event listeners
 */
function setupEventListeners() {
    chatForm.addEventListener('submit', handleSubmit);
    clearBtn.addEventListener('click', handleClear);
}

/**
 * Handle form submission
 */
async function handleSubmit(e) {
    e.preventDefault();
    
    const message = messageInput.value.trim();
    if (!message || isLoading) return;
    
    // Clear input and disable form
    messageInput.value = '';
    setLoading(true);
    
    // Remove welcome message if present
    const welcomeMsg = document.querySelector('.message-welcome');
    if (welcomeMsg) {
        welcomeMsg.remove();
    }
    
    // Add user message to chat
    addMessage('user', message);
    
    // Show loading indicator
    const loadingEl = addLoadingIndicator();
    
    try {
        // Send message to API
        const response = await fetch(`${API_URL}/chat`, {
            method: 'POST',
            headers: {
                'Content-Type': 'application/json'
            },
            body: JSON.stringify({
                message: message,
                session_id: sessionId
            })
        });
        
        if (!response.ok) {
            throw new Error(`API error: ${response.status}`);
        }
        
        const data = await response.json();
        
        // Store session ID
        if (data.session_id) {
            sessionId = data.session_id;
            localStorage.setItem(SESSION_STORAGE_KEY, sessionId);
            updateSessionBadge(true);
        }
        
        // Remove loading indicator
        loadingEl.remove();
        
        // Add assistant response
        addMessage('assistant', data.message);
        
        // Update metadata
        updateMetadata(data.metadata);
        
    } catch (error) {
        console.error('Chat error:', error);
        
        // Remove loading indicator
        loadingEl.remove();
        
        // Show error message
        addMessage('assistant', '⚠️ Sorry, I encountered an error. Please try again.', true);
        
        // Show error in metadata
        updateMetadata({
            error: error.message
        });
    } finally {
        setLoading(false);
        messageInput.focus();
    }
}

/**
 * Handle clear conversation
 */
function handleClear() {
    if (!confirm('Are you sure you want to clear this conversation?')) {
        return;
    }
    
    // Clear session storage
    sessionId = null;
    localStorage.removeItem(SESSION_STORAGE_KEY);
    
    // Clear chat messages
    chatMessages.innerHTML = `
        <div class="message-welcome">
            <div class="text-center py-5">
                <i class="ti ti-plane-departure text-indigo mb-3" style="font-size: 4rem;"></i>
                <h2 class="text-indigo mb-2">Welcome to Tripy!</h2>
                <p class="text-muted">Your AI-powered travel agent assistant</p>
                <p class="text-muted small">Ask me about destinations, weather, travel tips, and more!</p>
            </div>
        </div>
    `;
    
    // Clear metadata
    metadataContent.innerHTML = `
        <i class="ti ti-database-off mb-2" style="font-size: 2rem;"></i>
        <p class="small mb-0">No metadata yet</p>
        <p class="small">Send a message to see details</p>
    `;
    
    // Update session badge
    updateSessionBadge(false);
    
    messageInput.focus();
}

/**
 * Add message to chat
 */
function addMessage(role, content, isError = false) {
    const messageDiv = document.createElement('div');
    messageDiv.className = `chat-message ${role}`;
    
    const time = new Date().toLocaleTimeString([], { hour: '2-digit', minute: '2-digit' });
    
    const avatarIcon = role === 'user' ? 'ti-user' : 'ti-robot';
    
    messageDiv.innerHTML = `
        ${role === 'assistant' ? `
            <div class="message-avatar assistant">
                <i class="ti ${avatarIcon}"></i>
            </div>
        ` : ''}
        <div class="message-content ${role}">
            <div>${escapeHtml(content)}</div>
            <div class="message-time">${time}</div>
        </div>
        ${role === 'user' ? `
            <div class="message-avatar user">
                <i class="ti ${avatarIcon}"></i>
            </div>
        ` : ''}
    `;
    
    chatMessages.appendChild(messageDiv);
    scrollToBottom();
}

/**
 * Add loading indicator
 */
function addLoadingIndicator() {
    const loadingDiv = document.createElement('div');
    loadingDiv.className = 'loading-message';
    loadingDiv.innerHTML = `
        <div class="message-avatar assistant">
            <i class="ti ti-robot"></i>
        </div>
        <div class="loading-dots">
            <div class="loading-dot"></div>
            <div class="loading-dot"></div>
            <div class="loading-dot"></div>
        </div>
    `;
    
    chatMessages.appendChild(loadingDiv);
    scrollToBottom();
    
    return loadingDiv;
}

/**
 * Update metadata display
 */
function updateMetadata(metadata) {
    if (!metadata || Object.keys(metadata).length === 0) {
        return;
    }
    
    let html = '';
    
    // Model information
    if (metadata.model) {
        html += `
            <div class="metadata-item">
                <div class="metadata-label">Model</div>
                <div class="metadata-value">${escapeHtml(metadata.model)}</div>
            </div>
        `;
    }
    
    // Message count
    if (metadata.message_count) {
        html += `
            <div class="metadata-item">
                <div class="metadata-label">Messages in Session</div>
                <div class="metadata-value">${metadata.message_count}</div>
            </div>
        `;
    }
    
    // Finish reason
    if (metadata.finish_reason) {
        html += `
            <div class="metadata-item">
                <div class="metadata-label">Finish Reason</div>
                <div class="metadata-value">${escapeHtml(metadata.finish_reason)}</div>
            </div>
        `;
    }
    
    // Function calls
    if (metadata.function_calls && metadata.function_calls.length > 0) {
        html += `
            <div class="metadata-item">
                <div class="metadata-label">Function Calls</div>
                <div class="metadata-value">
        `;
        
        metadata.function_calls.forEach(fc => {
            const icon = getPluginIcon(fc.plugin);
            html += `
                <span class="function-call-badge">
                    <i class="ti ${icon}"></i>
                    ${escapeHtml(fc.function)}
                </span>
            `;
        });
        
        html += `
                </div>
            </div>
        `;
    }
    
    // Error
    if (metadata.error) {
        html += `
            <div class="metadata-item">
                <div class="metadata-label">Error</div>
                <div class="metadata-value text-danger">${escapeHtml(metadata.error)}</div>
            </div>
        `;
    }
    
    metadataContent.innerHTML = html || '<p class="text-muted small">No metadata available</p>';
}

/**
 * Get icon for plugin
 */
function getPluginIcon(plugin) {
    const icons = {
        'location_plugin': 'ti-map-pin',
        'time_plugin': 'ti-clock',
        'weather_plugin': 'ti-cloud'
    };
    return icons[plugin] || 'ti-function';
}

/**
 * Update session badge
 */
function updateSessionBadge(active) {
    if (active) {
        sessionBadge.innerHTML = '<i class="ti ti-circle-dot"></i> Session Active';
        sessionBadge.className = 'badge badge-outline text-indigo';
    } else {
        sessionBadge.innerHTML = '<i class="ti ti-circle"></i> New Session';
        sessionBadge.className = 'badge badge-outline text-muted';
    }
}

/**
 * Set loading state
 */
function setLoading(loading) {
    isLoading = loading;
    sendBtn.disabled = loading;
    messageInput.disabled = loading;
    
    if (loading) {
        sendBtn.innerHTML = '<i class="ti ti-loader-2 animate-spin"></i> Sending...';
    } else {
        sendBtn.innerHTML = '<i class="ti ti-send"></i> Send';
    }
}

/**
 * Scroll chat to bottom
 */
function scrollToBottom() {
    chatMessages.scrollTop = chatMessages.scrollHeight;
}

/**
 * Escape HTML to prevent XSS
 */
function escapeHtml(text) {
    const div = document.createElement('div');
    div.textContent = text;
    return div.innerHTML;
}

/**
 * Add spin animation to loader
 */
const style = document.createElement('style');
style.textContent = `
    .animate-spin {
        animation: spin 1s linear infinite;
    }
    @keyframes spin {
        from { transform: rotate(0deg); }
        to { transform: rotate(360deg); }
    }
`;
document.head.appendChild(style);
