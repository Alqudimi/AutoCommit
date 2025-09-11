import React, { useState } from 'react'
import { motion } from 'framer-motion'
import {
  User,
  Key,
  Bell,
  Palette,
  Shield,
  Database,
  Github,
  Slack,
  Mail,
  Save,
  Eye,
  EyeOff
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Input } from '@/components/ui/input'
import { Label } from '@/components/ui/label'
import { Switch } from '@/components/ui/switch'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Textarea } from '@/components/ui/textarea'
import { Badge } from '@/components/ui/badge'

const Settings = () => {
  const [settings, setSettings] = useState({
    profile: {
      name: 'John Doe',
      email: 'john.doe@example.com',
      avatar: '',
      timezone: 'UTC'
    },
    github: {
      token: '*********************',
      username: 'johndoe',
      connected: true
    },
    slack: {
      webhookUrl: 'https://hooks.slack.com/services/***',
      channel: '#dev-notifications',
      connected: true
    },
    notifications: {
      email: true,
      slack: true,
      desktop: false,
      commitGenerated: true,
      issuesClosed: true,
      prMerged: true,
      weeklyReports: true
    },
    appearance: {
      theme: 'system',
      language: 'en'
    },
    security: {
      twoFactorEnabled: false,
      sessionTimeout: 30
    },
    automation: {
      autoCommitEnabled: true,
      autoIssueManagement: true,
      autoPrManagement: true,
      weeklyReportsEnabled: true
    }
  })

  const [showTokens, setShowTokens] = useState({
    github: false,
    slack: false
  })

  const [isSaving, setIsSaving] = useState(false)

  const handleSave = async () => {
    setIsSaving(true)
    // Simulate API call
    setTimeout(() => {
      setIsSaving(false)
      console.log('Settings saved:', settings)
    }, 1000)
  }

  const handleSettingChange = (section, key, value) => {
    setSettings(prev => ({
      ...prev,
      [section]: {
        ...prev[section],
        [key]: value
      }
    }))
  }

  const toggleTokenVisibility = (service) => {
    setShowTokens(prev => ({
      ...prev,
      [service]: !prev[service]
    }))
  }

  const timezones = [
    { value: 'UTC', label: 'UTC' },
    { value: 'America/New_York', label: 'Eastern Time' },
    { value: 'America/Los_Angeles', label: 'Pacific Time' },
    { value: 'Europe/London', label: 'London' },
    { value: 'Europe/Paris', label: 'Paris' },
    { value: 'Asia/Tokyo', label: 'Tokyo' }
  ]

  const languages = [
    { value: 'en', label: 'English' },
    { value: 'es', label: 'Español' },
    { value: 'fr', label: 'Français' },
    { value: 'de', label: 'Deutsch' },
    { value: 'ar', label: 'العربية' }
  ]

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div className="flex flex-col sm:flex-row sm:items-center sm:justify-between">
        <div>
          <h1 className="text-3xl font-bold tracking-tight">Settings</h1>
          <p className="text-muted-foreground">
            Manage your account settings and preferences
          </p>
        </div>
        <Button onClick={handleSave} disabled={isSaving}>
          {isSaving ? (
            <>
              <div className="w-4 h-4 mr-2 animate-spin rounded-full border-2 border-current border-t-transparent" />
              Saving...
            </>
          ) : (
            <>
              <Save className="w-4 h-4 mr-2" />
              Save Changes
            </>
          )}
        </Button>
      </div>

      <Tabs defaultValue="profile" className="space-y-6">
        <TabsList className="grid w-full grid-cols-6">
          <TabsTrigger value="profile">Profile</TabsTrigger>
          <TabsTrigger value="integrations">Integrations</TabsTrigger>
          <TabsTrigger value="notifications">Notifications</TabsTrigger>
          <TabsTrigger value="appearance">Appearance</TabsTrigger>
          <TabsTrigger value="security">Security</TabsTrigger>
          <TabsTrigger value="automation">Automation</TabsTrigger>
        </TabsList>

        {/* Profile Settings */}
        <TabsContent value="profile">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <User className="w-5 h-5" />
                  Profile Information
                </CardTitle>
                <CardDescription>
                  Update your personal information and preferences
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                <div className="grid gap-4 md:grid-cols-2">
                  <div>
                    <Label htmlFor="name">Full Name</Label>
                    <Input
                      id="name"
                      value={settings.profile.name}
                      onChange={(e) => handleSettingChange('profile', 'name', e.target.value)}
                    />
                  </div>
                  <div>
                    <Label htmlFor="email">Email Address</Label>
                    <Input
                      id="email"
                      type="email"
                      value={settings.profile.email}
                      onChange={(e) => handleSettingChange('profile', 'email', e.target.value)}
                    />
                  </div>
                </div>

                <div>
                  <Label htmlFor="timezone">Timezone</Label>
                  <Select 
                    value={settings.profile.timezone} 
                    onValueChange={(value) => handleSettingChange('profile', 'timezone', value)}
                  >
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      {timezones.map((tz) => (
                        <SelectItem key={tz.value} value={tz.value}>
                          {tz.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>

                <div>
                  <Label htmlFor="avatar">Avatar URL</Label>
                  <Input
                    id="avatar"
                    placeholder="https://example.com/avatar.jpg"
                    value={settings.profile.avatar}
                    onChange={(e) => handleSettingChange('profile', 'avatar', e.target.value)}
                  />
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>

        {/* Integrations */}
        <TabsContent value="integrations">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
            className="space-y-6"
          >
            {/* GitHub Integration */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Github className="w-5 h-5" />
                  GitHub Integration
                  {settings.github.connected && (
                    <Badge className="bg-green-100 text-green-800 dark:bg-green-900/20 dark:text-green-400">
                      Connected
                    </Badge>
                  )}
                </CardTitle>
                <CardDescription>
                  Connect your GitHub account to enable repository management
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <Label htmlFor="github-username">GitHub Username</Label>
                  <Input
                    id="github-username"
                    value={settings.github.username}
                    onChange={(e) => handleSettingChange('github', 'username', e.target.value)}
                  />
                </div>
                <div>
                  <Label htmlFor="github-token">Personal Access Token</Label>
                  <div className="flex space-x-2">
                    <Input
                      id="github-token"
                      type={showTokens.github ? 'text' : 'password'}
                      value={settings.github.token}
                      onChange={(e) => handleSettingChange('github', 'token', e.target.value)}
                    />
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => toggleTokenVisibility('github')}
                    >
                      {showTokens.github ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                    </Button>
                  </div>
                  <p className="text-xs text-muted-foreground mt-1">
                    Required permissions: repo, read:user, read:org
                  </p>
                </div>
              </CardContent>
            </Card>

            {/* Slack Integration */}
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Slack className="w-5 h-5" />
                  Slack Integration
                  {settings.slack.connected && (
                    <Badge className="bg-green-100 text-green-800 dark:bg-green-900/20 dark:text-green-400">
                      Connected
                    </Badge>
                  )}
                </CardTitle>
                <CardDescription>
                  Configure Slack notifications for your team
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-4">
                <div>
                  <Label htmlFor="slack-webhook">Webhook URL</Label>
                  <div className="flex space-x-2">
                    <Input
                      id="slack-webhook"
                      type={showTokens.slack ? 'text' : 'password'}
                      value={settings.slack.webhookUrl}
                      onChange={(e) => handleSettingChange('slack', 'webhookUrl', e.target.value)}
                    />
                    <Button
                      variant="outline"
                      size="sm"
                      onClick={() => toggleTokenVisibility('slack')}
                    >
                      {showTokens.slack ? <EyeOff className="w-4 h-4" /> : <Eye className="w-4 h-4" />}
                    </Button>
                  </div>
                </div>
                <div>
                  <Label htmlFor="slack-channel">Default Channel</Label>
                  <Input
                    id="slack-channel"
                    placeholder="#dev-notifications"
                    value={settings.slack.channel}
                    onChange={(e) => handleSettingChange('slack', 'channel', e.target.value)}
                  />
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>

        {/* Notifications */}
        <TabsContent value="notifications">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Bell className="w-5 h-5" />
                  Notification Preferences
                </CardTitle>
                <CardDescription>
                  Choose how you want to be notified about events
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                <div>
                  <h4 className="text-sm font-medium mb-4">Notification Channels</h4>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <Mail className="w-4 h-4 text-muted-foreground" />
                        <div>
                          <Label htmlFor="email-notifications">Email Notifications</Label>
                          <p className="text-xs text-muted-foreground">Receive notifications via email</p>
                        </div>
                      </div>
                      <Switch
                        id="email-notifications"
                        checked={settings.notifications.email}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'email', checked)}
                      />
                    </div>

                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <Slack className="w-4 h-4 text-muted-foreground" />
                        <div>
                          <Label htmlFor="slack-notifications">Slack Notifications</Label>
                          <p className="text-xs text-muted-foreground">Send notifications to Slack</p>
                        </div>
                      </div>
                      <Switch
                        id="slack-notifications"
                        checked={settings.notifications.slack}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'slack', checked)}
                      />
                    </div>

                    <div className="flex items-center justify-between">
                      <div className="flex items-center space-x-3">
                        <Bell className="w-4 h-4 text-muted-foreground" />
                        <div>
                          <Label htmlFor="desktop-notifications">Desktop Notifications</Label>
                          <p className="text-xs text-muted-foreground">Show browser notifications</p>
                        </div>
                      </div>
                      <Switch
                        id="desktop-notifications"
                        checked={settings.notifications.desktop}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'desktop', checked)}
                      />
                    </div>
                  </div>
                </div>

                <div>
                  <h4 className="text-sm font-medium mb-4">Event Types</h4>
                  <div className="space-y-4">
                    <div className="flex items-center justify-between">
                      <Label htmlFor="commit-generated">Commit Messages Generated</Label>
                      <Switch
                        id="commit-generated"
                        checked={settings.notifications.commitGenerated}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'commitGenerated', checked)}
                      />
                    </div>

                    <div className="flex items-center justify-between">
                      <Label htmlFor="issues-closed">Issues Automatically Closed</Label>
                      <Switch
                        id="issues-closed"
                        checked={settings.notifications.issuesClosed}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'issuesClosed', checked)}
                      />
                    </div>

                    <div className="flex items-center justify-between">
                      <Label htmlFor="pr-merged">Pull Requests Merged</Label>
                      <Switch
                        id="pr-merged"
                        checked={settings.notifications.prMerged}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'prMerged', checked)}
                      />
                    </div>

                    <div className="flex items-center justify-between">
                      <Label htmlFor="weekly-reports">Weekly Reports Generated</Label>
                      <Switch
                        id="weekly-reports"
                        checked={settings.notifications.weeklyReports}
                        onCheckedChange={(checked) => handleSettingChange('notifications', 'weeklyReports', checked)}
                      />
                    </div>
                  </div>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>

        {/* Appearance */}
        <TabsContent value="appearance">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Palette className="w-5 h-5" />
                  Appearance & Language
                </CardTitle>
                <CardDescription>
                  Customize the look and feel of the application
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                <div>
                  <Label htmlFor="theme">Theme</Label>
                  <Select 
                    value={settings.appearance.theme} 
                    onValueChange={(value) => handleSettingChange('appearance', 'theme', value)}
                  >
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      <SelectItem value="light">Light</SelectItem>
                      <SelectItem value="dark">Dark</SelectItem>
                      <SelectItem value="system">System</SelectItem>
                    </SelectContent>
                  </Select>
                </div>

                <div>
                  <Label htmlFor="language">Language</Label>
                  <Select 
                    value={settings.appearance.language} 
                    onValueChange={(value) => handleSettingChange('appearance', 'language', value)}
                  >
                    <SelectTrigger>
                      <SelectValue />
                    </SelectTrigger>
                    <SelectContent>
                      {languages.map((lang) => (
                        <SelectItem key={lang.value} value={lang.value}>
                          {lang.label}
                        </SelectItem>
                      ))}
                    </SelectContent>
                  </Select>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>

        {/* Security */}
        <TabsContent value="security">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Shield className="w-5 h-5" />
                  Security Settings
                </CardTitle>
                <CardDescription>
                  Manage your account security and privacy
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                <div className="flex items-center justify-between">
                  <div>
                    <Label htmlFor="two-factor">Two-Factor Authentication</Label>
                    <p className="text-xs text-muted-foreground">Add an extra layer of security to your account</p>
                  </div>
                  <Switch
                    id="two-factor"
                    checked={settings.security.twoFactorEnabled}
                    onCheckedChange={(checked) => handleSettingChange('security', 'twoFactorEnabled', checked)}
                  />
                </div>

                <div>
                  <Label htmlFor="session-timeout">Session Timeout (minutes)</Label>
                  <Input
                    id="session-timeout"
                    type="number"
                    min="5"
                    max="480"
                    value={settings.security.sessionTimeout}
                    onChange={(e) => handleSettingChange('security', 'sessionTimeout', parseInt(e.target.value))}
                  />
                </div>

                <div className="pt-4 border-t">
                  <Button variant="destructive">
                    Change Password
                  </Button>
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>

        {/* Automation */}
        <TabsContent value="automation">
          <motion.div
            initial={{ opacity: 0, y: 20 }}
            animate={{ opacity: 1, y: 0 }}
            transition={{ duration: 0.3 }}
          >
            <Card>
              <CardHeader>
                <CardTitle className="flex items-center gap-2">
                  <Database className="w-5 h-5" />
                  Automation Settings
                </CardTitle>
                <CardDescription>
                  Configure default automation behavior for new repositories
                </CardDescription>
              </CardHeader>
              <CardContent className="space-y-6">
                <div className="flex items-center justify-between">
                  <div>
                    <Label htmlFor="auto-commit">Auto Commit Messages</Label>
                    <p className="text-xs text-muted-foreground">Enable automatic commit message generation by default</p>
                  </div>
                  <Switch
                    id="auto-commit"
                    checked={settings.automation.autoCommitEnabled}
                    onCheckedChange={(checked) => handleSettingChange('automation', 'autoCommitEnabled', checked)}
                  />
                </div>

                <div className="flex items-center justify-between">
                  <div>
                    <Label htmlFor="auto-issue">Auto Issue Management</Label>
                    <p className="text-xs text-muted-foreground">Automatically manage issues based on commits</p>
                  </div>
                  <Switch
                    id="auto-issue"
                    checked={settings.automation.autoIssueManagement}
                    onCheckedChange={(checked) => handleSettingChange('automation', 'autoIssueManagement', checked)}
                  />
                </div>

                <div className="flex items-center justify-between">
                  <div>
                    <Label htmlFor="auto-pr">Auto PR Management</Label>
                    <p className="text-xs text-muted-foreground">Automatically manage pull requests</p>
                  </div>
                  <Switch
                    id="auto-pr"
                    checked={settings.automation.autoPrManagement}
                    onCheckedChange={(checked) => handleSettingChange('automation', 'autoPrManagement', checked)}
                  />
                </div>

                <div className="flex items-center justify-between">
                  <div>
                    <Label htmlFor="weekly-reports-auto">Weekly Reports</Label>
                    <p className="text-xs text-muted-foreground">Generate weekly performance reports automatically</p>
                  </div>
                  <Switch
                    id="weekly-reports-auto"
                    checked={settings.automation.weeklyReportsEnabled}
                    onCheckedChange={(checked) => handleSettingChange('automation', 'weeklyReportsEnabled', checked)}
                  />
                </div>
              </CardContent>
            </Card>
          </motion.div>
        </TabsContent>
      </Tabs>
    </div>
  )
}

export default Settings

