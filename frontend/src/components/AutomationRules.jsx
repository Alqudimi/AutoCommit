import React, { useState } from 'react'
import { motion } from 'framer-motion'
import {
  Plus,
  Zap,
  Edit,
  Trash2,
  Play,
  Pause,
  Settings,
  GitBranch,
  MessageSquare,
  Users,
  Tag,
  Clock,
  CheckCircle
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Badge } from '@/components/ui/badge'
import { Switch } from '@/components/ui/switch'
import { Dialog, DialogContent, DialogDescription, DialogHeader, DialogTitle, DialogTrigger } from '@/components/ui/dialog'
import { Label } from '@/components/ui/label'
import { Input } from '@/components/ui/input'
import { Textarea } from '@/components/ui/textarea'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'

const AutomationRules = () => {
  const [rules, setRules] = useState([
    {
      id: 1,
      name: 'Auto-assign reviewers for frontend changes',
      description: 'Automatically assign frontend team members when files in /src/components are modified',
      type: 'pr_reviewer',
      repository: 'project-alpha',
      isActive: true,
      conditions: {
        filePatterns: ['/src/components/**', '/src/pages/**'],
        branchPatterns: ['feature/*', 'fix/*']
      },
      actions: {
        assignReviewers: ['john.doe', 'jane.smith'],
        addLabels: ['frontend', 'needs-review']
      },
      lastTriggered: '2 hours ago',
      triggerCount: 15
    },
    {
      id: 2,
      name: 'Auto-close issues on fix commits',
      description: 'Automatically close issues when commits contain "fixes #" or "closes #"',
      type: 'issue_management',
      repository: 'all',
      isActive: true,
      conditions: {
        commitPatterns: ['fixes #\\d+', 'closes #\\d+', 'resolves #\\d+']
      },
      actions: {
        closeIssue: true,
        addComment: 'Automatically closed by commit'
      },
      lastTriggered: '1 day ago',
      triggerCount: 8
    },
    {
      id: 3,
      name: 'Label PRs by size',
      description: 'Automatically label pull requests based on the number of changed lines',
      type: 'pr_labeling',
      repository: 'project-beta',
      isActive: false,
      conditions: {
        prSizeRanges: [
          { min: 0, max: 10, label: 'size/XS' },
          { min: 11, max: 50, label: 'size/S' },
          { min: 51, max: 200, label: 'size/M' },
          { min: 201, max: 500, label: 'size/L' },
          { min: 501, max: 9999, label: 'size/XL' }
        ]
      },
      actions: {
        addLabels: ['auto-labeled']
      },
      lastTriggered: 'Never',
      triggerCount: 0
    },
    {
      id: 4,
      name: 'Slack notifications for critical issues',
      description: 'Send Slack notifications when issues are labeled as "critical" or "urgent"',
      type: 'notification',
      repository: 'all',
      isActive: true,
      conditions: {
        issueLabels: ['critical', 'urgent', 'bug']
      },
      actions: {
        slackNotification: {
          channel: '#dev-alerts',
          message: 'Critical issue created: {{issue.title}}'
        }
      },
      lastTriggered: '3 days ago',
      triggerCount: 3
    }
  ])

  const [showCreateDialog, setShowCreateDialog] = useState(false)
  const [newRule, setNewRule] = useState({
    name: '',
    description: '',
    type: '',
    repository: '',
    conditions: {},
    actions: {}
  })

  const ruleTypes = [
    {
      value: 'pr_reviewer',
      label: 'PR Reviewer Assignment',
      description: 'Automatically assign reviewers to pull requests',
      icon: Users
    },
    {
      value: 'issue_management',
      label: 'Issue Management',
      description: 'Automatically manage issues based on commits',
      icon: MessageSquare
    },
    {
      value: 'pr_labeling',
      label: 'PR Labeling',
      description: 'Automatically add labels to pull requests',
      icon: Tag
    },
    {
      value: 'notification',
      label: 'Notifications',
      description: 'Send notifications to Slack or email',
      icon: Zap
    }
  ]

  const repositories = [
    { value: 'all', label: 'All Repositories' },
    { value: 'project-alpha', label: 'project-alpha' },
    { value: 'project-beta', label: 'project-beta' },
    { value: 'project-gamma', label: 'project-gamma' }
  ]

  const handleToggleRule = (ruleId) => {
    setRules(rules.map(rule =>
      rule.id === ruleId ? { ...rule, isActive: !rule.isActive } : rule
    ))
  }

  const handleDeleteRule = (ruleId) => {
    setRules(rules.filter(rule => rule.id !== ruleId))
  }

  const handleCreateRule = () => {
    const rule = {
      id: Date.now(),
      ...newRule,
      isActive: true,
      lastTriggered: 'Never',
      triggerCount: 0
    }
    setRules([...rules, rule])
    setNewRule({
      name: '',
      description: '',
      type: '',
      repository: '',
      conditions: {},
      actions: {}
    })
    setShowCreateDialog(false)
  }

  const getRuleTypeIcon = (type) => {
    const ruleType = ruleTypes.find(rt => rt.value === type)
    const Icon = ruleType?.icon || Zap
    return <Icon className="w-4 h-4" />
  }

  const getRuleTypeBadge = (type) => {
    const colors = {
      pr_reviewer: 'bg-blue-100 text-blue-800 dark:bg-blue-900/20 dark:text-blue-400',
      issue_management: 'bg-green-100 text-green-800 dark:bg-green-900/20 dark:text-green-400',
      pr_labeling: 'bg-purple-100 text-purple-800 dark:bg-purple-900/20 dark:text-purple-400',
      notification: 'bg-orange-100 text-orange-800 dark:bg-orange-900/20 dark:text-orange-400'
    }
    
    return (
      <Badge className={colors[type] || 'bg-gray-100 text-gray-800'}>
        {ruleTypes.find(rt => rt.value === type)?.label || type}
      </Badge>
    )
  }

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Automation Rules</h1>
          <p className="text-muted-foreground">
            Create and manage automated workflows for your repositories
          </p>
        </div>
        <Dialog open={showCreateDialog} onOpenChange={setShowCreateDialog}>
          <DialogTrigger asChild>
            <Button>
              <Plus className="w-4 h-4 mr-2" />
              Create Rule
            </Button>
          </DialogTrigger>
          <DialogContent className="max-w-2xl">
            <DialogHeader>
              <DialogTitle>Create Automation Rule</DialogTitle>
              <DialogDescription>
                Set up a new automation rule to streamline your workflow
              </DialogDescription>
            </DialogHeader>
            <Tabs defaultValue="basic" className="w-full">
              <TabsList className="grid w-full grid-cols-3">
                <TabsTrigger value="basic">Basic Info</TabsTrigger>
                <TabsTrigger value="conditions">Conditions</TabsTrigger>
                <TabsTrigger value="actions">Actions</TabsTrigger>
              </TabsList>
              
              <TabsContent value="basic" className="space-y-4">
                <div>
                  <Label htmlFor="rule-name">Rule Name</Label>
                  <Input
                    id="rule-name"
                    placeholder="Enter rule name"
                    value={newRule.name}
                    onChange={(e) => setNewRule({ ...newRule, name: e.target.value })}
                  />
                </div>
                
                <div>
                  <Label htmlFor="rule-description">Description</Label>
                  <Textarea
                    id="rule-description"
                    placeholder="Describe what this rule does"
                    value={newRule.description}
                    onChange={(e) => setNewRule({ ...newRule, description: e.target.value })}
                  />
                </div>
                
                <div>
                  <Label htmlFor="rule-type">Rule Type</Label>
                  <Select value={newRule.type} onValueChange={(value) => setNewRule({ ...newRule, type: value })}>
                    <SelectTrigger>
                      <SelectValue placeholder="Select rule type" />
                    </SelectTrigger>
                    <SelectContent>
                      {ruleTypes.map((type) => (
                        <SelectItem key={type.value} value={type.value}>
                          <div className="flex items-center space-x-2">
                            <type.icon className="w-4 h-4" />
                            <div>
                              <div className="font-medium">{type.label}</div>
                              <div className="text-xs text-muted-foreground">{type.description}</div>
                            </div>
                          </div>
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
                
                <div>
                  <Label htmlFor="rule-repository">Repository</Label>
                  <Select value={newRule.repository} onValueChange={(value) => setNewRule({ ...newRule, repository: value })}>
                    <SelectTrigger>
                      <SelectValue placeholder="Select repository" />
                    </SelectTrigger>
                    <SelectContent>
                      {repositories.map((repo) => (
                        <SelectItem key={repo.value} value={repo.value}>
                          {repo.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
              </TabsContent>
              
              <TabsContent value="conditions" className="space-y-4">
                <div className="text-sm text-muted-foreground">
                  Configure when this rule should trigger
                </div>
                {/* Conditions form would go here based on rule type */}
                <div>
                  <Label>File Patterns (one per line)</Label>
                  <Textarea placeholder="/src/**&#10;/docs/**" />
                </div>
                <div>
                  <Label>Branch Patterns (one per line)</Label>
                  <Textarea placeholder="feature/*&#10;fix/*" />
                </div>
              </TabsContent>
              
              <TabsContent value="actions" className="space-y-4">
                <div className="text-sm text-muted-foreground">
                  Define what actions to take when conditions are met
                </div>
                {/* Actions form would go here based on rule type */}
                <div>
                  <Label>Reviewers (comma separated)</Label>
                  <Input placeholder="john.doe, jane.smith" />
                </div>
                <div>
                  <Label>Labels (comma separated)</Label>
                  <Input placeholder="needs-review, frontend" />
                </div>
              </TabsContent>
            </Tabs>
            
            <div className="flex justify-end space-x-2 pt-4">
              <Button variant="outline" onClick={() => setShowCreateDialog(false)}>
                Cancel
              </Button>
              <Button onClick={handleCreateRule}>
                Create Rule
              </Button>
            </div>
          </DialogContent>
        </Dialog>
      </div>

      {/* Rules List */}
      <div className="space-y-4">
        {rules.map((rule, index) => (
          <motion.div
            key={rule.id}
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ delay: index * 0.1 }}
          >
            <Card className={`transition-all ${rule.isActive ? 'border-primary/20 bg-primary/5' : 'opacity-60'}`}>
              <CardHeader>
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center space-x-3 mb-2">
                      <div className={`p-2 rounded-lg ${rule.isActive ? 'bg-primary text-primary-foreground' : 'bg-muted text-muted-foreground'}`}>
                        {getRuleTypeIcon(rule.type)}
                      </div>
                      <div>
                        <CardTitle className="text-lg">{rule.name}</CardTitle>
                        <div className="flex items-center space-x-2 mt-1">
                          {getRuleTypeBadge(rule.type)}
                          <Badge variant="outline">
                            {repositories.find(r => r.value === rule.repository)?.label}
                          </Badge>
                        </div>
                      </div>
                    </div>
                    <CardDescription className="text-sm">
                      {rule.description}
                    </CardDescription>
                  </div>
                  
                  <div className="flex items-center space-x-2">
                    <Switch
                      checked={rule.isActive}
                      onCheckedChange={() => handleToggleRule(rule.id)}
                    />
                    <Button variant="ghost" size="sm">
                      <Edit className="w-4 h-4" />
                    </Button>
                    <Button 
                      variant="ghost" 
                      size="sm" 
                      onClick={() => handleDeleteRule(rule.id)}
                      className="text-destructive hover:text-destructive"
                    >
                      <Trash2 className="w-4 h-4" />
                    </Button>
                  </div>
                </div>
              </CardHeader>
              
              <CardContent>
                <div className="grid gap-4 md:grid-cols-2">
                  {/* Conditions */}
                  <div>
                    <h4 className="text-sm font-medium mb-2 flex items-center">
                      <Settings className="w-4 h-4 mr-2" />
                      Conditions
                    </h4>
                    <div className="space-y-1 text-sm text-muted-foreground">
                      {rule.conditions.filePatterns && (
                        <div>File patterns: {rule.conditions.filePatterns.join(', ')}</div>
                      )}
                      {rule.conditions.branchPatterns && (
                        <div>Branch patterns: {rule.conditions.branchPatterns.join(', ')}</div>
                      )}
                      {rule.conditions.commitPatterns && (
                        <div>Commit patterns: {rule.conditions.commitPatterns.join(', ')}</div>
                      )}
                      {rule.conditions.issueLabels && (
                        <div>Issue labels: {rule.conditions.issueLabels.join(', ')}</div>
                      )}
                    </div>
                  </div>
                  
                  {/* Actions */}
                  <div>
                    <h4 className="text-sm font-medium mb-2 flex items-center">
                      <Zap className="w-4 h-4 mr-2" />
                      Actions
                    </h4>
                    <div className="space-y-1 text-sm text-muted-foreground">
                      {rule.actions.assignReviewers && (
                        <div>Assign reviewers: {rule.actions.assignReviewers.join(', ')}</div>
                      )}
                      {rule.actions.addLabels && (
                        <div>Add labels: {rule.actions.addLabels.join(', ')}</div>
                      )}
                      {rule.actions.closeIssue && (
                        <div>Close linked issues</div>
                      )}
                      {rule.actions.slackNotification && (
                        <div>Send Slack notification to {rule.actions.slackNotification.channel}</div>
                      )}
                    </div>
                  </div>
                </div>
                
                {/* Stats */}
                <div className="flex items-center justify-between mt-4 pt-4 border-t">
                  <div className="flex items-center space-x-4 text-sm text-muted-foreground">
                    <div className="flex items-center space-x-1">
                      <Clock className="w-4 h-4" />
                      <span>Last triggered: {rule.lastTriggered}</span>
                    </div>
                    <div className="flex items-center space-x-1">
                      <CheckCircle className="w-4 h-4" />
                      <span>Triggered {rule.triggerCount} times</span>
                    </div>
                  </div>
                  
                  <div className="flex items-center space-x-2">
                    <Button variant="outline" size="sm">
                      View Logs
                    </Button>
                    <Button variant="outline" size="sm">
                      Test Rule
                    </Button>
                  </div>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        ))}
      </div>

      {/* Empty State */}
      {rules.length === 0 && (
        <motion.div
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          className="text-center py-12"
        >
          <Zap className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
          <h3 className="text-lg font-semibold mb-2">No automation rules yet</h3>
          <p className="text-muted-foreground mb-4">
            Create your first automation rule to streamline your workflow
          </p>
          <Button onClick={() => setShowCreateDialog(true)}>
            <Plus className="w-4 h-4 mr-2" />
            Create Your First Rule
          </Button>
        </motion.div>
      )}
    </div>
  )
}

export default AutomationRules

