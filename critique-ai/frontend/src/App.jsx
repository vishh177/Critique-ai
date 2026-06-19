import React, { useState } from 'react';

export default function App() {
  const [messages, setMessages] = useState([
    { sender: 'ai', text: "Welcome. Upload your resume and state your target role to begin the critique session." }
  ]);
  const [input, setInput] = useState('');
  const [role, setRole] = useState('');
  const [isInterviewStarted, setIsInterviewStarted] = useState(false);

  const handleSendMessage = (e) => {
    e.preventDefault();
    if (!input.trim()) return;
    
    setMessages([...messages, { sender: 'user', text: input }]);
    setInput('');
  };

  return (
    <div className="flex h-screen bg-slate-950 text-slate-100 font-sans">
      {/* LEFT PANEL: Context / Setup */}
      <div className="w-1/3 border-r border-slate-800 p-6 flex flex-col justify-between bg-slate-900">
        <div>
          <h1 className="text-xl font-bold tracking-wider text-indigo-400 mb-6">CRITIQUE.AI</h1>
          <div className="space-y-4">
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">Target Role</label>
              <input 
                type="text" 
                placeholder="e.g. Software Engineer" 
                value={role}
                onChange={(e) => setRole(e.target.value)}
                className="w-full bg-slate-950 border border-slate-800 rounded px-3 py-2 text-sm focus:outline-none focus:border-indigo-500 transition-colors"
              />
            </div>
            <div>
              <label className="block text-xs font-semibold uppercase tracking-wider text-slate-400 mb-2">Resume (PDF)</label>
              <input 
                type="file" 
                accept=".pdf"
                className="w-full bg-slate-950 border border-slate-800 rounded px-3 py-2 text-sm file:mr-4 file:py-1 file:px-2 file:rounded file:border-0 file:text-xs file:font-semibold file:bg-indigo-600 file:text-white hover:file:bg-indigo-700 file:cursor-pointer"
              />
            </div>
          </div>
        </div>
        <button 
          onClick={() => setIsInterviewStarted(true)}
          className="w-full bg-indigo-600 hover:bg-indigo-700 text-white font-medium py-2.5 rounded transition-colors text-sm shadow-lg shadow-indigo-900/20"
        >
          {isInterviewStarted ? "Restart Session" : "Start Adversarial Interview"}
        </button>
      </div>

      {/* RIGHT PANEL: Chat Arena */}
      <div className="w-2/3 flex flex-col h-full bg-slate-950">
        <div className="flex-1 overflow-y-auto p-6 space-y-4">
          {messages.map((msg, index) => (
            <div key={index} className={`flex ${msg.sender === 'user' ? 'justify-end' : 'justify-start'}`}>
              <div className={`max-w-xl rounded-lg px-4 py-3 text-sm leading-relaxed ${
                msg.sender === 'user' 
                  ? 'bg-indigo-600 text-white rounded-br-none' 
                  : 'bg-slate-900 border border-slate-800 text-slate-200 rounded-bl-none'
              }`}>
                {msg.text}
              </div>
            </div>
          ))}
        </div>
        <form onSubmit={handleSendMessage} className="p-4 border-t border-slate-900 bg-slate-900/50 flex gap-3">
          <input 
            type="text"
            placeholder={isInterviewStarted ? "Type your response..." : "Start the interview to unlock typing..."}
            disabled={!isInterviewStarted}
            value={input}
            onChange={(e) => setInput(e.target.value)}
            className="flex-1 bg-slate-950 border border-slate-800 rounded-lg px-4 py-2.5 text-sm focus:outline-none focus:border-indigo-500 disabled:opacity-50 transition-colors"
          />
          <button 
            type="submit"
            disabled={!isInterviewStarted}
            className="bg-slate-800 hover:bg-slate-700 border border-slate-700 text-slate-200 px-5 py-2.5 rounded-lg text-sm font-medium transition-colors disabled:opacity-50"
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}