import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import {
  Plus,
  Search,
  Filter,
  GitBranch,
  Star,
  Eye,
  Settings,
  Trash2,
  ExternalLink,
  Users,
  Calendar,
  Activity
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Badge } from '@/components/ui/badge'
import { Switch } from '@/components/ui/switch'
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog'
import { Label } from '@/components/ui/label'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'

const Repositories = () => {
  const [repositories, setRepositories] = useState([
    {
      id: 1,
      name: 'project-alpha',
      fullName: 'user/project-alpha',
      description: 'A modern web application with React and Node.js',
      language: 'JavaScript',
      stars: 156,
      watchers: 23,
      forks: 45,
      lastCommit: '2 hours ago',
      status: 'active',
      autocommitEnabled: true,
      autoIssueManagement: true,
      autoPrManagement: true,
      weeklyReports: true,
      private: false,
      contributors: 4
    },
    {
      id: 2,
      name: 'project-beta',
      fullName: 'user/project-beta',
      description: 'Machine learning toolkit for data analysis',
      language: 'Python',
      stars: 89,
      watchers: 12,
      forks: 23,
      lastCommit: '1 day ago',
      status: 'active',
      autocommitEnabled: true,
      autoIssueManagement: false,
      autoPrManagement: true,
      weeklyReports: true,
      private: true,
      contributors: 3
    },
    {
      id: 3,
      name: 'project-gamma',
      fullName: 'user/project-gamma',
      description: 'Mobile app development framework',
      language: 'TypeScript',
      stars: 67,
      watchers: 8,
      forks: 15,
      lastCommit: '3 days ago',
      status: 'maintenance',
      autocommitEnabled: false,
      autoIssueManagement: true,
      autoPrManagement: false,
      weeklyReports: false,
      private: false,
      contributors: 2
    },
    {
      id: 4,
      name: 'project-delta',
      fullName: 'user/project-delta',
      description: 'Legacy system migration tools',
      language: 'Java',
      stars: 34,
      watchers: 5,
      forks: 8,
      lastCommit: '2 weeks ago',
      status: 'archived',
      autocommitEnabled: false,
      autoIssueManagement: false,
      autoPrManagement: false,
      weeklyReports: false,
      private: true,
      contributors: 1
    }
  ])

  const [searchTerm, setSearchTerm] = useState('')
  const [filterStatus, setFilterStatus] = useState('all')
  const [filterLanguage, setFilterLanguage] = useState('all')
  const [showAddDialog, setShowAddDialog] = useState(false)
  const [newRepoUrl, setNewRepoUrl] = useState('')

  const filteredRepositories = repositories.filter(repo => {
    const matchesSearch = repo.name.toLowerCase().includes(searchTerm.toLowerCase()) ||
                         repo.description.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesStatus = filterStatus === 'all' || repo.status === filterStatus
    const matchesLanguage = filterLanguage === 'all' || repo.language === filterLanguage
    
    return matchesSearch && matchesStatus && matchesLanguage
  })

  const getStatusBadge = (status) => {
    const variants = {
      active: 'bg-green-100 text-green-800 dark:bg-green-900/20 dark:text-green-400',
      maintenance: 'bg-yellow-100 text-yellow-800 dark:bg-yellow-900/20 dark:text-yellow-400',
      archived: 'bg-gray-100 text-gray-800 dark:bg-gray-900/20 dark:text-gray-400'
    }
    
    return (
      <Badge className={variants[status]}>
        {status}
      </Badge>
    )
  }

  const getLanguageColor = (language) => {
    const colors = {
      JavaScript: 'bg-yellow-500',
      TypeScript: 'bg-blue-500',
      Python: 'bg-green-500',
      Java: 'bg-red-500',
      'C++': 'bg-purple-500',
      Go: 'bg-cyan-500'
    }
    return colors[language] || 'bg-gray-500'
  }

  const handleToggleSetting = (repoId, setting) => {
    setRepositories(repos =>
      repos.map(repo =>
        repo.id === repoId
          ? { ...repo, [setting]: !repo[setting] }
          : repo
      )
    )
  }

  const handleAddRepository = () => {
    // In a real app, this would make an API call to add the repository
    console.log('Adding repository:', newRepoUrl)
    setNewRepoUrl('')
    setShowAddDialog(false)
  }

  const uniqueLanguages = [...new Set(repositories.map(repo => repo.language))]

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Repositories</h1>
          <p className="text-muted-foreground">
            Manage your GitHub repositories and automation settings
          </p>
        </div>
        <Dialog open={showAddDialog} onOpenChange={setShowAddDialog}>
          <DialogTrigger asChild>
            <Button className="mt-4 sm:mt-0">
              <Plus className="w-4 h-4 mr-2" />
              Add Repository
            </Button>
          </DialogTrigger>
          <DialogContent>
            <DialogHeader>
              <DialogTitle>Add New Repository</DialogTitle>
              <DialogDescription>
                Enter the GitHub repository URL to add it to AutoCommit
              </DialogDescription>
            </DialogHeader>
            <div className="space-y-4">
              <div>
                <Label htmlFor="repo-url">Repository URL</Label>
                <Input
                  id="repo-url"
                  placeholder="https://github.com/username/repository"
                  value={newRepoUrl}
                  onChange={(e) => setNewRepoUrl(e.target.value)}
                />
              </div>
              <div className="flex justify-end space-x-2">
                <Button variant="outline" onClick={() => setShowAddDialog(false)}>
                  Cancel
                </Button>
                <Button onClick={handleAddRepository}>
                  Add Repository
                </Button>
              </div>
            </div>
          </DialogContent>
        </Dialog>
      </div>

      {/* Filters and Search */}
      <div className="flex flex-col sm:flex-row gap-4">
        <div className="relative flex-1">
          <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-4 h-4 text-muted-foreground" />
          <Input
            placeholder="Search repositories..."
            value={searchTerm}
            onChange={(e) => setSearchTerm(e.target.value)}
            className="pl-10"
          />
        </div>
        <Select value={filterStatus} onValueChange={setFilterStatus}>
          <SelectTrigger className="w-full sm:w-40">
            <SelectValue placeholder="Status" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All Status</SelectItem>
            <SelectItem value="active">Active</SelectItem>
            <SelectItem value="maintenance">Maintenance</SelectItem>
            <SelectItem value="archived">Archived</SelectItem>
          </SelectContent>
        </Select>
        <Select value={filterLanguage} onValueChange={setFilterLanguage}>
          <SelectTrigger className="w-full sm:w-40">
            <SelectValue placeholder="Language" />
          </SelectTrigger>
          <SelectContent>
            <SelectItem value="all">All Languages</SelectItem>
            {uniqueLanguages.map(lang => (
              <SelectItem key={lang} value={lang}>{lang}</SelectItem>
            ))}
          </SelectContent>
        </Select>
      </div>

      {/* Repository Grid */}
      <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-3">
        {filteredRepositories.map((repo, index) => (
          <motion.div
            key={repo.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <Card className="h-full hover:shadow-lg transition-shadow">
              <CardHeader className="pb-3">
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <CardTitle className="text-lg flex items-center gap-2">
                      <GitBranch className="w-5 h-5" />
                      {repo.name}
                      {repo.private && (
                        <Badge variant="secondary" className="text-xs">
                          Private
                        </Badge>
                      )}
                    </CardTitle>
                    <CardDescription className="mt-1">
                      {repo.description}
                    </CardDescription>
                  </div>
                  {getStatusBadge(repo.status)}
                </div>
              </CardHeader>
              
              <CardContent className="space-y-4">
                {/* Repository Stats */}
                <div className="flex items-center justify-between text-sm text-muted-foreground">
                  <div className="flex items-center space-x-4">
                    <div className="flex items-center space-x-1">
                      <div className={`w-3 h-3 rounded-full ${getLanguageColor(repo.language)}`} />
                      <span>{repo.language}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <Star className="w-4 h-4" />
                      <span>{repo.stars}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <Users className="w-4 h-4" />
                      <span>{repo.contributors}</span>
                    </div>
                  </div>
                </div>

                {/* Last Commit */}
                <div className="flex items-center space-x-2 text-sm text-muted-foreground">
                  <Calendar className="w-4 h-4" />
                  <span>Last commit {repo.lastCommit}</span>
                </div>

                {/* Automation Settings */}
                <div className="space-y-3 pt-2 border-t">
                  <div className="flex items-center justify-between">
                    <Label htmlFor={`autocommit-${repo.id}`} className="text-sm">
                      Auto Commit Messages
                    </Label>
                    <Switch
                      id={`autocommit-${repo.id}`}
                      checked={repo.autocommitEnabled}
                      onCheckedChange={() => handleToggleSetting(repo.id, 'autocommitEnabled')}
                    />
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <Label htmlFor={`auto-issue-${repo.id}`} className="text-sm">
                      Auto Issue Management
                    </Label>
                    <Switch
                      id={`auto-issue-${repo.id}`}
                      checked={repo.autoIssueManagement}
                      onCheckedChange={() => handleToggleSetting(repo.id, 'autoIssueManagement')}
                    />
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <Label htmlFor={`auto-pr-${repo.id}`} className="text-sm">
                      Auto PR Management
                    </Label>
                    <Switch
                      id={`auto-pr-${repo.id}`}
                      checked={repo.autoPrManagement}
                      onCheckedChange={() => handleToggleSetting(repo.id, 'autoPrManagement')}
                    />
                  </div>
                  
                  <div className="flex items-center justify-between">
                    <Label htmlFor={`weekly-reports-${repo.id}`} className="text-sm">
                      Weekly Reports
                    </Label>
                    <Switch
                      id={`weekly-reports-${repo.id}`}
                      checked={repo.weeklyReports}
                      onCheckedChange={() => handleToggleSetting(repo.id, 'weeklyReports')}
                    />
                  </div>
                </div>

                {/* Action Buttons */}
                <div className="flex space-x-2 pt-2">
                  <Button variant="outline" size="sm" className="flex-1">
                    <ExternalLink className="w-4 h-4 mr-2" />
                    View on GitHub
                  </Button>
                  <Button variant="outline" size="sm">
                    <Settings className="w-4 h-4" />
                  </Button>
                  <Button variant="outline" size="sm" className="text-destructive hover:text-destructive">
                    <Trash2 className="w-4 h-4" />
                  </Button>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      {/* Empty State */}
      {filteredRepositories.length === 0 && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="text-center py-12"
        >
          <GitBranch className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
          <h3 className="text-lg font-semibold mb-2">No repositories found</h3>
          <p className="text-muted-foreground mb-4">
            {searchTerm || filterStatus !== 'all' || filterLanguage !== 'all'
              ? 'Try adjusting your search or filters'
              : 'Get started by adding your first repository'
            }
          </p>
          {!searchTerm && filterStatus === 'all' && filterLanguage === 'all' && (
            <Button onClick={() => setShowAddDialog(true)}>
              <Plus className="w-4 h-4 mr-2" />
              Add Repository
            </Button>
          )}
        </motion.div>
      )}
    </div>
  )
}

export default Repositories

