import React from 'react'
import { Link, useLocation } from 'react-router-dom'
import { motion } from 'framer-motion'
import {
  LayoutDashboard,
  GitBranch,
  MessageSquare,
  BarChart3,
  Settings,
  Zap,
  X,
  Github
} from 'lucide-react'

const Sidebar = ({ onClose }) => {
  const location = useLocation()

  const menuItems = [
    {
      name: 'Dashboard',
      path: '/dashboard',
      icon: LayoutDashboard,
      description: 'Overview and statistics'
    },
    {
      name: 'Repositories',
      path: '/repositories',
      icon: GitBranch,
      description: 'Manage your repositories'
    },
    {
      name: 'Commit Generator',
      path: '/commit-generator',
      icon: MessageSquare,
      description: 'Generate smart commit messages'
    },
    {
      name: 'Reports',
      path: '/reports',
      icon: BarChart3,
      description: 'Performance analytics'
    },
    {
      name: 'Automation',
      path: '/automation',
      icon: Zap,
      description: 'Automation rules and workflows'
    },
    {
      name: 'Settings',
      path: '/settings',
      icon: Settings,
      description: 'Application settings'
    }
  ]

  return (
    <div className="flex flex-col h-full bg-sidebar text-sidebar-foreground">
      {/* Header */}
      <div className="flex items-center justify-between p-6 border-b border-sidebar-border">
        <div className="flex items-center space-x-3">
          <div className="w-8 h-8 bg-primary rounded-lg flex items-center justify-center">
            <Github className="w-5 h-5 text-primary-foreground" />
          </div>
          <div>
            <h1 className="text-lg font-bold">AutoCommit</h1>
            <p className="text-xs text-sidebar-foreground/60">by Alqudimi Technology</p>
          </div>
        </div>
        <button
          onClick={onClose}
          className="lg:hidden p-2 rounded-lg hover:bg-sidebar-accent transition-colors"
        >
          <X className="w-5 h-5" />
        </button>
      </div>

      {/* Navigation */}
      <nav className="flex-1 p-4 space-y-2">
        {menuItems.map((item) => {
          const Icon = item.icon
          const isActive = location.pathname === item.path

          return (
            <Link
              key={item.path}
              to={item.path}
              className="block"
              onClick={() => window.innerWidth < 1024 && onClose()}
            >
              <motion.div
                whileHover={{ scale: 1.02 }}
                whileTap={{ scale: 0.98 }}
                className={`
                  flex items-center space-x-3 p-3 rounded-lg transition-all duration-200
                  ${isActive 
                    ? 'bg-sidebar-primary text-sidebar-primary-foreground shadow-lg' 
                    : 'hover:bg-sidebar-accent text-sidebar-foreground hover:text-sidebar-accent-foreground'
                  }
                `}
              >
                <Icon className={`w-5 h-5 ${isActive ? 'text-sidebar-primary-foreground' : ''}`} />
                <div className="flex-1">
                  <div className="font-medium">{item.name}</div>
                  <div className={`text-xs ${isActive ? 'text-sidebar-primary-foreground/80' : 'text-sidebar-foreground/60'}`}>
                    {item.description}
                  </div>
                </div>
              </motion.div>
            </Link>
          )
        })}
      </nav>

      {/* Footer */}
      <div className="p-4 border-t border-sidebar-border">
        <div className="text-center">
          <p className="text-xs text-sidebar-foreground/60">
            © 2024 Alqudimi Technology
          </p>
          <p className="text-xs text-sidebar-foreground/60 mt-1">
            All rights reserved
          </p>
        </div>
      </div>
    </div>
  )
}

export default Sidebar

