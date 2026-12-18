import React, { useEffect, useState } from 'react';
import { api } from './services/api';
import { useSpeechRecognition, useSpeechSynthesis } from './hooks/useSpeech';
import { Mic, MicOff, Volume2, Play, CheckCircle2, LayoutDashboard, FileText, BookOpen, BarChart3, Settings } from 'lucide-react';

export default function App() {
  const [tab, setTab] = useState('dashboard');
  const [stats, setStats] = useState({ total_interviews: 0, total_mock_tests: 0, average_mock_score: 0, best_score: 0, recent_activity: [] });
  const [session, setSession] = useState(null);
  const [answer, setAnswer] = useState('');
  const [feedback, setFeedback] = useState(null);
  const [report, setReport] = useState(null);
  const { speaking, speak } = useSpeechSynthesis();
  const { listening, supported, start, stop } = useSpeechRecognition((txt) => setAnswer(txt));

  useEffect(() => {
    api.getAnalytics().then(setStats).catch(() => {});
  }, [tab]);

  const handleStartInterview = async () => {
    const res = await api.startInterview({ mode: 'Quick', difficulty: 'Intermediate', categories: [] });
    setSession(res);
    setFeedback(null);
    setReport(null);
    setAnswer('');
    speak(res.question.question);
  };

  const handleSubmitAnswer = async () => {
    if (!session || !answer.trim()) return;
    stop();
    const res = await api.submitAnswer({ session_id: session.session_id, question_id: session.question.id, answer });
    setFeedback(res.evaluation);
    if (res.next_question) {
      setSession({ ...session, current_index: res.next_index, question: res.next_question });
      setAnswer('');
    } else {
      const endRes = await api.endInterview(session.session_id);
      setReport(endRes.report);
      setSession(null);
    }
  };

  return (
    <div className="min-h-screen bg-slate-50 text-slate-900 flex">
      <aside className="w-64 bg-white border-r border-slate-200 p-4 flex flex-col gap-2">
        <div className="mb-4">
          <h1 className="text-lg font-bold text-blue-700">HCL InterviewPro AI</h1>
          <p className="text-xs text-slate-500">Practice Smarter. Speak Confidently.</p>
        </div>
        {[
          { id: 'dashboard', label: 'Dashboard', icon: LayoutDashboard },
          { id: 'interview', label: 'Voice Interview', icon: Mic },
          { id: 'mocktest', label: 'Mock Test', icon: FileText },
          { id: 'bank', label: 'Question Bank', icon: BookOpen },
          { id: 'performance', label: 'Performance', icon: BarChart3 },
          { id: 'settings', label: 'Settings', icon: Settings },
        ].map((item) => {
          const Icon = item.icon;
          return (
            <button key={item.id} onClick={() => setTab(item.id)} className={`flex items-center gap-2 px-3 py-2 rounded-lg text-sm font-medium ${tab === item.id ? 'bg-blue-600 text-white' : 'hover:bg-slate-100'}`}>
              <Icon className="w-4 h-4" /> {item.label}
            </button>
          );
        })}
      </aside>
      <main className="flex-1 p-8 max-w-5xl">
        {tab === 'dashboard' && (
          <div className="space-y-6">
            <h2 className="text-2xl font-bold">Welcome to HCL InterviewPro AI</h2>
            <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
              <div className="bg-white p-4 rounded-xl border">Interviews: <strong>{stats.total_interviews}</strong></div>
              <div className="bg-white p-4 rounded-xl border">Mock Tests: <strong>{stats.total_mock_tests}</strong></div>
              <div className="bg-white p-4 rounded-xl border">Avg Score: <strong>{stats.average_mock_score}%</strong></div>
              <div className="bg-white p-4 rounded-xl border">Best Score: <strong>{stats.best_score}%</strong></div>
            </div>
            <button onClick={() => { setTab('interview'); handleStartInterview(); }} className="px-5 py-3 bg-blue-600 text-white rounded-xl font-medium inline-flex items-center gap-2">
              <Play className="w-4 h-4" /> Start Quick Voice Interview
            </button>
          </div>
        )}
        {tab === 'interview' && (
          <div className="space-y-4">
            {!session && !report && (
              <button onClick={handleStartInterview} className="px-5 py-3 bg-blue-600 text-white rounded-xl font-medium">Start Voice Interview</button>
            )}
            {session && (
              <div className="bg-white p-6 rounded-2xl border space-y-4">
                <div className="text-xs font-semibold text-purple-600 uppercase">{session.question.category} · {session.question.difficulty}</div>
                <p className="text-lg font-medium">{session.question.question}</p>
                <div className="flex gap-2">
                  <button onClick={() => speak(session.question.question)} className="px-3 py-2 border rounded-lg inline-flex items-center gap-1 text-sm"><Volume2 className="w-4 h-4" /> {speaking ? 'Speaking...' : 'Read Aloud'}</button>
                  {supported && (
                    <button onClick={() => (listening ? stop() : start())} className={`px-3 py-2 rounded-lg inline-flex items-center gap-1 text-sm ${listening ? 'bg-rose-600 text-white' : 'bg-blue-50 text-blue-700'}`}>
                      {listening ? <MicOff className="w-4 h-4" /> : <Mic className="w-4 h-4" />} {listening ? 'Stop Mic' : 'Answer by Voice'}
                    </button>
                  )}
                </div>
                <textarea rows={4} value={answer} onChange={(e) => setAnswer(e.target.value)} placeholder="Speak or type your answer..." className="w-full p-3 border rounded-xl" />
                <button onClick={handleSubmitAnswer} className="px-4 py-2 bg-blue-600 text-white rounded-lg inline-flex items-center gap-2"><CheckCircle2 className="w-4 h-4" /> Submit Answer</button>
              </div>
            )}
            {feedback && (
              <div className="bg-blue-50 border border-blue-200 p-4 rounded-xl text-sm space-y-1">
                <div><strong>Technical Score:</strong> {feedback.technical_score}/100</div>
                <div>{feedback.feedback}</div>
              </div>
            )}
            {report && (
              <div className="bg-white border p-6 rounded-2xl space-y-2">
                <h3 className="text-xl font-bold">Interview Report</h3>
                <p>Technical: {report.technical_score}/100 · Communication: {report.communication_score}/100 · Confidence: {report.confidence_score}/100</p>
                <p>Accuracy: {report.accuracy}% ({report.correct_count} correct / {report.incorrect_count} to improve)</p>
              </div>
            )}
          </div>
        )}
        {tab !== 'dashboard' && tab !== 'interview' && (
          <div className="bg-white p-6 rounded-2xl border text-slate-600">
            Use the standalone interactive web preview for the full rich experience, or expand this React component with the corresponding <code>/api</code> endpoint in <code>src/services/api.js</code>.
          </div>
        )}
      </main>
    </div>
  );
}
