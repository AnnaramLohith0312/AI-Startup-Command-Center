import { useState } from 'react'
import { LayoutDashboard, Inbox, CheckSquare, ListTodo, Settings, Menu, Bell, User } from 'lucide-react'
import ThreeDScene from './components/ThreeDScene'
import './App.css'

function App() {
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const navigation = [
    { name: 'Dashboard', icon: LayoutDashboard, current: true },
    { name: 'Inbox', icon: Inbox, current: false },
    { name: 'Approvals', icon: CheckSquare, current: false },
    { name: 'Tasks', icon: ListTodo, current: false },
  ]

  return (
    <div className="min-h-screen bg-slate-50 flex font-sans">
      {/* Sidebar for Desktop */}
      <aside className="hidden md:flex w-64 flex-col bg-white border-r border-slate-200">
        <div className="h-16 flex items-center px-6 border-b border-slate-200">
          <span className="text-xl font-bold text-indigo-600">AI Startup OS</span>
        </div>
        <nav className="flex-1 px-4 py-6 space-y-1">
          {navigation.map((item) => (
            <a
              key={item.name}
              href="#"
              className={`flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium transition-colors ${
                item.current 
                  ? 'bg-indigo-50 text-indigo-700' 
                  : 'text-slate-600 hover:bg-slate-100 hover:text-slate-900'
              }`}
            >
              <item.icon className="w-5 h-5" />
              {item.name}
            </a>
          ))}
        </nav>
        <div className="p-4 border-t border-slate-200">
          <a href="#" className="flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium text-slate-600 hover:bg-slate-100 transition-colors">
            <Settings className="w-5 h-5" />
            Settings
          </a>
        </div>
      </aside>

      {/* Main Content Area */}
      <div className="flex-1 flex flex-col min-w-0">
        {/* Top Header */}
        <header className="h-16 bg-white border-b border-slate-200 flex items-center justify-between px-4 sm:px-6">
          <div className="flex items-center gap-3 md:hidden">
            <button 
              onClick={() => setSidebarOpen(!sidebarOpen)}
              className="p-2 -ml-2 rounded-lg text-slate-500 hover:bg-slate-100"
            >
              <Menu className="w-6 h-6" />
            </button>
            <span className="text-lg font-bold text-indigo-600">AI OS</span>
          </div>
          
          <div className="flex-1" />

          <div className="flex items-center gap-4">
            <button className="p-2 text-slate-400 hover:text-slate-500 rounded-full hover:bg-slate-100 transition-colors">
              <Bell className="w-5 h-5" />
            </button>
            <div className="w-8 h-8 rounded-full bg-indigo-100 flex items-center justify-center text-indigo-600 font-medium border border-indigo-200">
              <User className="w-5 h-5" />
            </div>
          </div>
        </header>

        {/* Dashboard Content */}
        <main className="flex-1 p-4 sm:p-6 lg:p-8 overflow-auto">
          <div className="max-w-7xl mx-auto space-y-6">
            <div>
              <h1 className="text-2xl sm:text-3xl font-bold text-slate-900">Dashboard</h1>
              <p className="mt-1 text-sm text-slate-500">Welcome to your AI Startup OS overview.</p>
            </div>
            
            {/* 3D Scene Panel */}
            <section aria-label="3D Visualization Panel">
              <ThreeDScene />
            </section>
          </div>
        </main>
      </div>

      {/* Mobile Sidebar Overlay (simple fallback) */}
      {sidebarOpen && (
        <div 
          className="fixed inset-0 z-50 bg-slate-900/50 md:hidden"
          onClick={() => setSidebarOpen(false)}
        >
          <div 
            className="w-64 h-full bg-white"
            onClick={e => e.stopPropagation()}
          >
            <div className="h-16 flex items-center px-6 border-b border-slate-200">
              <span className="text-xl font-bold text-indigo-600">AI Startup OS</span>
            </div>
            <nav className="p-4 space-y-1">
              {navigation.map((item) => (
                <a
                  key={item.name}
                  href="#"
                  className={`flex items-center gap-3 px-3 py-2 rounded-lg text-sm font-medium ${
                    item.current 
                      ? 'bg-indigo-50 text-indigo-700' 
                      : 'text-slate-600 hover:bg-slate-100'
                  }`}
                >
                  <item.icon className="w-5 h-5" />
                  {item.name}
                </a>
              ))}
            </nav>
          </div>
        </div>
      )}
    </div>
  )
}

export default App
