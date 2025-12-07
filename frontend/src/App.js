import React, { useState, useEffect, useRef } from 'react';
import { Mic, MicOff, Send, User, Bot, Trash2, Menu, X, LogIn, LogOut, CreditCard, TrendingUp, DollarSign, Award, Calendar, BarChart3, Loader } from 'lucide-react';
import { LineChart, Line, BarChart, Bar, PieChart, Pie, Cell, XAxis, YAxis, CartesianGrid, Tooltip, Legend, ResponsiveContainer } from 'recharts';

const API_URL = 'http://localhost:5000/api';

const users = {
  'USER001': { name: 'Rajesh Kumar', card: 'Platinum', status: 'Active', balance: 55000, limit: 200000 },
  'USER002': { name: 'Priya Sharma', card: 'Gold', status: 'Active', balance: 18000, limit: 150000 },
  'USER003': { name: 'Amit Patel', card: 'Classic', status: 'Overdue', balance: 75000, limit: 100000 }
};

const COLORS = ['#3b82f6', '#10b981', '#f59e0b', '#ef4444', '#8b5cf6'];

function App() {
  const [isAuthenticated, setIsAuthenticated] = useState(false);
  const [userType, setUserType] = useState('guest');
  const [currentUser, setCurrentUser] = useState(null);
  const [sessionId, setSessionId] = useState(null);
  const [messages, setMessages] = useState([
    {
      text: "👋 Hi! I'm your AI Credit Card Assistant.\n\nI can help you with:\n• Account information and balance\n• Transaction history\n• Rewards and benefits\n• Card applications\n• EMI conversions\n• And much more!\n\nHow can I assist you today?",
      isUser: false,
      timestamp: new Date()
    }
  ]);
  const [inputMessage, setInputMessage] = useState('');
  const [isLoading, setIsLoading] = useState(false);
  const [isRecording, setIsRecording] = useState(false);
  const [showSidebar, setShowSidebar] = useState(false);
  const [showLoginModal, setShowLoginModal] = useState(false);
  const [showDashboard, setShowDashboard] = useState(false);
  const [stats, setStats] = useState(null);
  
  const messagesEndRef = useRef(null);
  const textareaRef = useRef(null);
  const mediaRecorderRef = useRef(null);
  const audioChunksRef = useRef([]);

  const scrollToBottom = () => {
    messagesEndRef.current?.scrollIntoView({ behavior: 'smooth' });
  };

  useEffect(() => {
    scrollToBottom();
  }, [messages]);

  useEffect(() => {
    if (textareaRef.current) {
      textareaRef.current.style.height = 'auto';
      textareaRef.current.style.height = textareaRef.current.scrollHeight + 'px';
    }
  }, [inputMessage]);

  const addMessage = (text, isUser = false) => {
    setMessages(prev => [...prev, {
      text,
      isUser,
      timestamp: new Date()
    }]);
  };

  const handleLogin = async (userId) => {
    try {
      const response = await fetch(`${API_URL}/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ user_id: userId })
      });

      const data = await response.json();

      if (data.success) {
        setIsAuthenticated(true);
        setUserType(data.user_type);
        setCurrentUser(userId);
        setSessionId(data.session_id);
        setShowLoginModal(false);
        setShowDashboard(true);
        addMessage(`✅ Welcome back, ${data.user_info.name}!\n\nYour ${data.user_info.card_type} is active. How can I help you today?`);
      }
    } catch (error) {
      addMessage('❌ Connection error. Please ensure the backend server is running.');
      console.error('Login error:', error);
    }
  };

  const handleLogout = async () => {
    try {
      if (sessionId) {
        await fetch(`${API_URL}/auth/logout`, {
          method: 'POST',
          headers: { 'Content-Type': 'application/json' },
          body: JSON.stringify({ session_id: sessionId })
        });
      }
      
      setIsAuthenticated(false);
      setUserType('guest');
      setCurrentUser(null);
      setSessionId(null);
      setShowDashboard(false);
      setMessages([{
        text: "You've been logged out. You can still ask general questions or login again anytime!",
        isUser: false,
        timestamp: new Date()
      }]);
    } catch (error) {
      console.error('Logout error:', error);
    }
  };

  const sendMessage = async (messageText = inputMessage) => {
    const message = messageText.trim();
    if (!message || isLoading) return;

    addMessage(message, true);
    setInputMessage('');
    setIsLoading(true);

    try {
      const response = await fetch(`${API_URL}/chat`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          user_id: currentUser,
          message: message,
          session_id: sessionId,
          channel: 'web'
        })
      });

      const data = await response.json();

      if (data.success) {
        setSessionId(data.session_id);
        setUserType(data.user_type);
        addMessage(data.response);
      } else {
        addMessage('❌ Sorry, I encountered an error. Please try again.');
      }
    } catch (error) {
      addMessage('❌ Connection error. Please ensure the backend server is running on port 5000.');
      console.error('Error:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const startRecording = async () => {
    try {
      const stream = await navigator.mediaDevices.getUserMedia({ audio: true });
      const mediaRecorder = new MediaRecorder(stream);
      mediaRecorderRef.current = mediaRecorder;
      audioChunksRef.current = [];

      mediaRecorder.ondataavailable = (event) => {
        audioChunksRef.current.push(event.data);
      };

      mediaRecorder.onstop = async () => {
        const audioBlob = new Blob(audioChunksRef.current, { type: 'audio/webm' });
        await sendVoiceMessage(audioBlob);
        stream.getTracks().forEach(track => track.stop());
      };

      mediaRecorder.start();
      setIsRecording(true);
    } catch (error) {
      console.error('Error accessing microphone:', error);
      addMessage('❌ Could not access microphone. Please check permissions.');
    }
  };

  const stopRecording = () => {
    if (mediaRecorderRef.current && isRecording) {
      mediaRecorderRef.current.stop();
      setIsRecording(false);
    }
  };

  const sendVoiceMessage = async (audioBlob) => {
    setIsLoading(true);
    addMessage('🎤 Processing voice...', true);

    try {
      const formData = new FormData();
      formData.append('audio_file', audioBlob, 'voice.webm');
      if (currentUser) formData.append('user_id', currentUser);
      if (sessionId) formData.append('session_id', sessionId);

      const response = await fetch(`${API_URL}/voice`, {
        method: 'POST',
        body: formData
      });

      const data = await response.json();

      if (data.success) {
        setSessionId(data.session_id);
        setUserType(data.user_type);
        setMessages(prev => {
          const newMessages = [...prev];
          newMessages[newMessages.length - 1] = {
            text: data.transcribed_text,
            isUser: true,
            timestamp: new Date()
          };
          return newMessages;
        });
        addMessage(data.response);
      } else {
        addMessage('❌ Voice processing failed. Please try again.');
      }
    } catch (error) {
      addMessage('❌ Error processing voice input.');
      console.error('Error:', error);
    } finally {
      setIsLoading(false);
    }
  };

  const clearChat = () => {
    setMessages([{
      text: isAuthenticated 
        ? "Chat cleared. How can I help you today?"
        : "Chat cleared. You can ask me anything about credit cards!",
      isUser: false,
      timestamp: new Date()
    }]);
  };

  const handleKeyPress = (e) => {
    if (e.key === 'Enter' && !e.shiftKey) {
      e.preventDefault();
      sendMessage();
    }
  };

  const formatTime = (date) => {
    return date.toLocaleTimeString('en-US', { hour: '2-digit', minute: '2-digit' });
  };

  // Mock data for charts
  const getUserData = () => {
    if (!currentUser) return null;
    
    const spendingData = [
      { month: 'Jul', amount: 35000 },
      { month: 'Aug', amount: 42000 },
      { month: 'Sep', amount: 38000 },
      { month: 'Oct', amount: 52000 },
      { month: 'Nov', amount: 48000 },
      { month: 'Dec', amount: 55000 }
    ];

    const categoryData = [
      { name: 'Shopping', value: 18000, color: '#3b82f6' },
      { name: 'Dining', value: 12000, color: '#10b981' },
      { name: 'Travel', value: 15000, color: '#f59e0b' },
      { name: 'Groceries', value: 8000, color: '#ef4444' },
      { name: 'Others', value: 2000, color: '#8b5cf6' }
    ];

    return { spendingData, categoryData };
  };

  const handleQuickAction = (message) => {
    setShowDashboard(false);
    setTimeout(() => {
      sendMessage(message);
    }, 100);
  };

  const renderDashboard = () => {
    if (!isAuthenticated || !currentUser) return null;

    const user = users[currentUser];
    const data = getUserData();
    const utilization = ((user.balance / user.limit) * 100).toFixed(1);

    return (
      <div className="p-6 bg-gray-50 space-y-6">
        {/* Header Stats */}
        <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
          <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Outstanding</p>
                <p className="text-2xl font-bold text-gray-900">₹{user.balance.toLocaleString()}</p>
              </div>
              <DollarSign className="text-blue-600" size={32} />
            </div>
          </div>

          <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Credit Limit</p>
                <p className="text-2xl font-bold text-gray-900">₹{user.limit.toLocaleString()}</p>
              </div>
              <CreditCard className="text-green-600" size={32} />
            </div>
          </div>

          <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Utilization</p>
                <p className="text-2xl font-bold text-gray-900">{utilization}%</p>
              </div>
              <TrendingUp className="text-orange-600" size={32} />
            </div>
          </div>

          <div className="bg-white p-4 rounded-xl shadow-sm border border-gray-200">
            <div className="flex items-center justify-between">
              <div>
                <p className="text-sm text-gray-600">Reward Points</p>
                <p className="text-2xl font-bold text-gray-900">8,450</p>
              </div>
              <Award className="text-purple-600" size={32} />
            </div>
          </div>
        </div>

        {/* Charts */}
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Spending Trend */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
            <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
              <BarChart3 size={20} className="text-blue-600" />
              Monthly Spending Trend
            </h3>
            <ResponsiveContainer width="100%" height={250}>
              <LineChart data={data.spendingData}>
                <CartesianGrid strokeDasharray="3 3" stroke="#e5e7eb" />
                <XAxis dataKey="month" stroke="#6b7280" />
                <YAxis stroke="#6b7280" />
                <Tooltip 
                  contentStyle={{ backgroundColor: '#fff', border: '1px solid #e5e7eb', borderRadius: '8px' }}
                  formatter={(value) => [`₹${value.toLocaleString()}`, 'Spent']}
                />
                <Line type="monotone" dataKey="amount" stroke="#3b82f6" strokeWidth={3} dot={{ fill: '#3b82f6', r: 4 }} />
              </LineChart>
            </ResponsiveContainer>
          </div>

          {/* Category Breakdown */}
          <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
            <h3 className="text-lg font-semibold mb-4 flex items-center gap-2">
              <Award size={20} className="text-green-600" />
              Spending by Category
            </h3>
            <ResponsiveContainer width="100%" height={250}>
              <PieChart>
                <Pie
                  data={data.categoryData}
                  cx="50%"
                  cy="50%"
                  labelLine={false}
                  label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                  outerRadius={80}
                  fill="#8884d8"
                  dataKey="value"
                >
                  {data.categoryData.map((entry, index) => (
                    <Cell key={`cell-${index}`} fill={entry.color} />
                  ))}
                </Pie>
                <Tooltip formatter={(value) => `₹${value.toLocaleString()}`} />
              </PieChart>
            </ResponsiveContainer>
          </div>
        </div>

        {/* Quick Actions */}
        <div className="bg-white p-6 rounded-xl shadow-sm border border-gray-200">
          <h3 className="text-lg font-semibold mb-4">Quick Actions</h3>
          <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
            <button
              onClick={() => handleQuickAction("Show my account balance")}
              className="p-3 bg-blue-50 hover:bg-blue-100 text-blue-700 rounded-lg text-sm font-medium transition-colors"
            >
              Check Balance
            </button>
            <button
              onClick={() => handleQuickAction("Show my recent transactions")}
              className="p-3 bg-green-50 hover:bg-green-100 text-green-700 rounded-lg text-sm font-medium transition-colors"
            >
              Transactions
            </button>
            <button
              onClick={() => handleQuickAction("Pay my bill")}
              className="p-3 bg-purple-50 hover:bg-purple-100 text-purple-700 rounded-lg text-sm font-medium transition-colors"
            >
              Pay Bill
            </button>
            <button
              onClick={() => handleQuickAction("Check my reward points")}
              className="p-3 bg-orange-50 hover:bg-orange-100 text-orange-700 rounded-lg text-sm font-medium transition-colors"
            >
              Rewards
            </button>
          </div>
        </div>
      </div>
    );
  };

  return (
    <div className="flex h-screen bg-gray-100 font-sans">
      {/* Sidebar */}
      <div className={`fixed inset-y-0 left-0 z-50 w-72 bg-white shadow-xl transform transition-transform duration-300 lg:relative lg:translate-x-0 ${showSidebar ? 'translate-x-0' : '-translate-x-full'}`}>
        <div className="flex flex-col h-full">
          <div className="p-6 bg-gradient-to-r from-blue-600 to-blue-700 text-white">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-xl font-bold">💳 CardBot AI</h2>
              <button onClick={() => setShowSidebar(false)} className="lg:hidden hover:bg-blue-500 rounded p-1">
                <X size={24} />
              </button>
            </div>
            <p className="text-sm text-blue-100">Intelligent Assistant</p>
          </div>

          {!isAuthenticated ? (
            <div className="p-6 space-y-3">
              <div className="bg-gradient-to-br from-gray-50 to-gray-100 rounded-lg p-4">
                <div className="flex items-center gap-3 mb-2">
                  <div className="w-10 h-10 bg-gray-400 rounded-full flex items-center justify-center text-white">
                    <User size={20} />
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900">Guest Mode</h3>
                    <p className="text-xs text-gray-600">Information only</p>
                  </div>
                </div>
              </div>
              <button
                onClick={() => setShowLoginModal(true)}
                className="w-full py-2 px-4 bg-blue-600 hover:bg-blue-700 text-white rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
              >
                <LogIn size={18} />
                Login
              </button>
            </div>
          ) : (
            <div className="p-6 space-y-3">
              <div className="bg-gradient-to-br from-blue-50 to-blue-100 rounded-lg p-4">
                <div className="flex items-center gap-3 mb-3">
                  <div className="w-12 h-12 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold text-lg">
                    {users[currentUser]?.name.charAt(0)}
                  </div>
                  <div>
                    <h3 className="font-semibold text-gray-900">{users[currentUser]?.name}</h3>
                    <p className="text-xs text-gray-600">{users[currentUser]?.card} Card</p>
                  </div>
                </div>
                <button
                  onClick={() => setShowDashboard(!showDashboard)}
                  className="w-full py-2 px-3 bg-blue-600 hover:bg-blue-700 text-white rounded-lg text-sm font-medium transition-colors"
                >
                  {showDashboard ? 'Hide Dashboard' : 'Show Dashboard'}
                </button>
              </div>
              <button
                onClick={handleLogout}
                className="w-full py-2 px-4 bg-gray-200 hover:bg-gray-300 text-gray-700 rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
              >
                <LogOut size={18} />
                Logout
              </button>
            </div>
          )}

          {!isAuthenticated && (
            <div className="p-6 border-t">
              <h3 className="text-sm font-semibold text-gray-700 mb-3">Try Demo Accounts</h3>
              <div className="space-y-2">
                {Object.entries(users).map(([id, user]) => (
                  <button
                    key={id}
                    onClick={() => handleLogin(id)}
                    className="w-full text-left px-3 py-2 bg-gray-50 hover:bg-blue-50 border border-gray-200 hover:border-blue-300 rounded-lg transition-colors text-sm"
                  >
                    <div className="font-medium text-gray-900">{user.name}</div>
                    <div className="text-xs text-gray-600">{user.card} • {id}</div>
                  </button>
                ))}
              </div>
            </div>
          )}

          <div className="p-6 mt-auto">
            <button
              onClick={clearChat}
              className="w-full py-3 px-4 bg-red-50 hover:bg-red-100 text-red-700 rounded-lg font-medium transition-colors flex items-center justify-center gap-2"
            >
              <Trash2 size={18} />
              Clear Chat
            </button>
          </div>
        </div>
      </div>

      {/* Main Area */}
      <div className="flex-1 flex flex-col overflow-hidden">
        {/* Header */}
        <div className="bg-white border-b px-6 py-4 flex items-center justify-between">
          <div className="flex items-center gap-4">
            <button onClick={() => setShowSidebar(true)} className="lg:hidden hover:bg-gray-100 rounded p-2">
              <Menu size={24} />
            </button>
            <div className="flex items-center gap-3">
              <div className="w-10 h-10 bg-gradient-to-br from-blue-500 to-blue-600 rounded-full flex items-center justify-center">
                <Bot size={20} className="text-white" />
              </div>
              <div>
                <h1 className="text-lg font-bold text-gray-900">Credit Card Assistant</h1>
                <p className="text-xs text-gray-500">
                  {isAuthenticated ? `${users[currentUser]?.name}'s Account` : 'Guest Mode'}
                </p>
              </div>
            </div>
          </div>
          <div className="flex items-center gap-2">
            <div className="w-2 h-2 bg-green-500 rounded-full animate-pulse"></div>
            <span className="text-sm text-gray-600 hidden sm:inline">AI Active</span>
          </div>
        </div>

        {/* Dashboard or Chat */}
        <div className="flex-1 overflow-y-auto">
          {showDashboard && isAuthenticated ? (
            renderDashboard()
          ) : (
            <div className="p-6 space-y-4 bg-gray-50">
              {messages.map((msg, idx) => (
                <div key={idx} className={`flex ${msg.isUser ? 'justify-end' : 'justify-start'} animate-fadeIn`}>
                  <div className={`flex gap-3 max-w-2xl ${msg.isUser ? 'flex-row-reverse' : ''}`}>
                    <div className={`flex-shrink-0 w-8 h-8 rounded-full flex items-center justify-center ${
                      msg.isUser ? 'bg-blue-600' : 'bg-gray-300'
                    }`}>
                      {msg.isUser ? <User size={18} className="text-white" /> : <Bot size={18} className="text-gray-700" />}
                    </div>
                    <div className={`flex flex-col ${msg.isUser ? 'items-end' : 'items-start'}`}>
                      <div className={`rounded-2xl px-4 py-3 ${
                        msg.isUser 
                          ? 'bg-blue-600 text-white rounded-tr-sm' 
                          : 'bg-white text-gray-900 shadow-sm rounded-tl-sm border border-gray-200'
                      }`}>
                        <p className="text-sm whitespace-pre-wrap leading-relaxed">{msg.text}</p>
                      </div>
                      <span className="text-xs text-gray-500 mt-1 px-2">{formatTime(msg.timestamp)}</span>
                    </div>
                  </div>
                </div>
              ))}

              {isLoading && (
                <div className="flex justify-start animate-fadeIn">
                  <div className="flex gap-3 max-w-2xl">
                    <div className="flex-shrink-0 w-8 h-8 rounded-full bg-gray-300 flex items-center justify-center">
                      <Bot size={18} className="text-gray-700" />
                    </div>
                    <div className="bg-white rounded-2xl rounded-tl-sm px-4 py-3 shadow-sm border border-gray-200">
                      <div className="flex gap-1">
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '0ms' }}></div>
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '150ms' }}></div>
                        <div className="w-2 h-2 bg-gray-400 rounded-full animate-bounce" style={{ animationDelay: '300ms' }}></div>
                      </div>
                    </div>
                  </div>
                </div>
              )}

              <div ref={messagesEndRef} />
            </div>
          )}
        </div>

        {/* Input Area */}
        <div className="bg-white border-t px-6 py-4">
          <div className="max-w-4xl mx-auto">
            <div className="flex items-end gap-3">
              <div className="flex-1 relative">
                <textarea
                  ref={textareaRef}
                  value={inputMessage}
                  onChange={(e) => setInputMessage(e.target.value)}
                  onKeyPress={handleKeyPress}
                  placeholder="Type your message..."
                  rows={1}
                  className="w-full px-4 py-3 border border-gray-300 rounded-2xl focus:outline-none focus:ring-2 focus:ring-blue-500 resize-none text-sm"
                  style={{ maxHeight: '120px', minHeight: '48px' }}
                  disabled={isLoading}
                />
              </div>
              
              <button
                onClick={isRecording ? stopRecording : startRecording}
                disabled={isLoading}
                className={`p-3 rounded-full transition-all ${
                  isRecording 
                    ? 'bg-red-500 hover:bg-red-600 animate-pulse' 
                    : 'bg-gray-200 hover:bg-gray-300'
                } disabled:opacity-50 disabled:cursor-not-allowed`}
              >
                {isRecording ? <MicOff size={20} className="text-white" /> : <Mic size={20} className="text-gray-700" />}
              </button>

              <button
                onClick={() => sendMessage()}
                disabled={isLoading || !inputMessage.trim()}
                className="p-3 rounded-full bg-blue-600 hover:bg-blue-700 disabled:opacity-50 disabled:cursor-not-allowed transition-all"
              >
                {isLoading ? <Loader size={20} className="text-white animate-spin" /> : <Send size={20} className="text-white" />}
              </button>
            </div>
          </div>
        </div>
      </div>

      {/* Login Modal */}
      {showLoginModal && (
        <div className="fixed inset-0 bg-black bg-opacity-50 z-50 flex items-center justify-center p-4">
          <div className="bg-white rounded-xl shadow-2xl max-w-md w-full p-6">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold text-gray-900">Login</h2>
              <button onClick={() => setShowLoginModal(false)} className="text-gray-400 hover:text-gray-600">
                <X size={24} />
              </button>
            </div>
            
            <div className="space-y-3">
              {Object.entries(users).map(([id, user]) => (
                <button
                  key={id}
                  onClick={() => handleLogin(id)}
                  className="w-full text-left px-4 py-3 bg-gray-50 hover:bg-blue-50 border-2 border-gray-200 hover:border-blue-500 rounded-lg transition-all"
                >
                  <div className="flex items-center gap-3">
                    <div className="w-10 h-10 bg-blue-600 rounded-full flex items-center justify-center text-white font-bold">
                      {user.name.charAt(0)}
                    </div>
                    <div>
                      <div className="font-semibold text-gray-900">{user.name}</div>
                      <div className="text-xs text-gray-600">{user.card} • {id}</div>
                    </div>
                  </div>
                </button>
              ))}
            </div>
          </div>
        </div>
      )}

      {showSidebar && (
        <div 
          className="fixed inset-0 bg-black bg-opacity-50 z-40 lg:hidden"
          onClick={() => setShowSidebar(false)}
        />
      )}
    </div>
  );
}

export default App;