import React, { useState } from 'react'
import { motion } from 'framer-motion'
import {
  Wand2,
  Copy,
  Check,
  RefreshCw,
  FileText,
  GitCommit,
  Settings,
  Upload,
  Download
} from 'lucide-react'
import { Card, CardContent, CardDescription, CardHeader, CardTitle } from '@/components/ui/card'
import { Button } from '@/components/ui/button'
import { Textarea } from '@/components/ui/textarea'
import { Badge } from '@/components/ui/badge'
import { Select, SelectContent, SelectItem, SelectTrigger, SelectValue } from '@/components/ui/select'
import { Label } from '@/components/ui/label'
import { Tabs, TabsContent, TabsList, TabsTrigger } from '@/components/ui/tabs'
import { Slider } from '@/components/ui/slider'

const CommitGenerator = () => {
  const [diffContent, setDiffContent] = useState('')
  const [fileList, setFileList] = useState('')
  const [templateType, setTemplateType] = useState('conventional')
  const [messageCount, setMessageCount] = useState([3])
  const [generatedMessages, setGeneratedMessages] = useState([])
  const [isGenerating, setIsGenerating] = useState(false)
  const [copiedIndex, setCopiedIndex] = useState(null)

  const templates = [
    {
      value: 'conventional',
      label: 'Conventional Commits',
      description: 'feat:, fix:, docs:, style:, refactor:, test:, chore:'
    },
    {
      value: 'angular',
      label: 'Angular Style',
      description: 'type(scope): description'
    },
    {
      value: 'gitmoji',
      label: 'Gitmoji',
      description: 'Emoji-based commit messages'
    },
    {
      value: 'simple',
      label: 'Simple',
      description: 'Clear and concise descriptions'
    }
  ]

  const exampleDiff = `diff --git a/src/components/UserProfile.jsx b/src/components/UserProfile.jsx
index 1234567..abcdefg 100644
--- a/src/components/UserProfile.jsx
+++ b/src/components/UserProfile.jsx
@@ -15,6 +15,12 @@ const UserProfile = ({ user }) => {
   const [isEditing, setIsEditing] = useState(false)
   const [formData, setFormData] = useState(user)
 
+  const handleSave = async () => {
+    try {
+      await updateUserProfile(formData)
+      setIsEditing(false)
+    } catch (error) {
+      console.error('Failed to update profile:', error)
+    }
+  }
+
   return (
     <div className="user-profile">
       <h2>{user.name}</h2>`

  const exampleMessages = [
    {
      type: 'conventional',
      message: 'feat(user): add profile update functionality',
      description: 'Implements save functionality for user profile editing with error handling'
    },
    {
      type: 'conventional',
      message: 'feat: implement user profile save feature',
      description: 'Adds async save handler with try-catch error handling for profile updates'
    },
    {
      type: 'conventional',
      message: 'feat(profile): add save functionality to user profile component',
      description: 'Introduces handleSave method with API call and error handling'
    }
  ]

  const handleGenerate = async () => {
    if (!diffContent.trim()) {
      return
    }

    setIsGenerating(true)
    
    // Simulate API call
    setTimeout(() => {
      setGeneratedMessages(exampleMessages.slice(0, messageCount[0]))
      setIsGenerating(false)
    }, 2000)
  }

  const handleCopy = async (message, index) => {
    try {
      await navigator.clipboard.writeText(message)
      setCopiedIndex(index)
      setTimeout(() => setCopiedIndex(null), 2000)
    } catch (err) {
      console.error('Failed to copy:', err)
    }
  }

  const loadExample = () => {
    setDiffContent(exampleDiff)
    setFileList('src/components/UserProfile.jsx')
  }

  return (
    <div className="space-y-8">
      {/* Page Header */}
      <div>
        <h1 className="text-3xl font-bold tracking-tight">Commit Message Generator</h1>
        <p className="text-muted-foreground">
          Generate intelligent commit messages from your code changes using AI
        </p>
      </div>

      <div className="grid gap-8 lg:grid-cols-2">
        {/* Input Section */}
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <FileText className="w-5 h-5" />
                Code Changes
              </CardTitle>
              <CardDescription>
                Paste your git diff or describe the changes you made
              </CardDescription>
            </CardHeader>
            <CardContent className="space-y-4">
              <Tabs defaultValue="diff" className="w-full">
                <TabsList className="grid w-full grid-cols-2">
                  <TabsTrigger value="diff">Git Diff</TabsTrigger>
                  <TabsTrigger value="files">File List</TabsTrigger>
                </TabsList>
                
                <TabsContent value="diff" className="space-y-4">
                  <div>
                    <Label htmlFor="diff-content">Git Diff Output</Label>
                    <Textarea
                      id="diff-content"
                      placeholder="Paste your git diff output here..."
                      value={diffContent}
                      onChange={(e) => setDiffContent(e.target.value)}
                      className="min-h-[200px] font-mono text-sm"
                    />
                  </div>
                  <Button variant="outline" onClick={loadExample} className="w-full">
                    <Upload className="w-4 h-4 mr-2" />
                    Load Example Diff
                  </Button>
                </TabsContent>
                
                <TabsContent value="files" className="space-y-4">
                  <div>
                    <Label htmlFor="file-list">Changed Files</Label>
                    <Textarea
                      id="file-list"
                      placeholder="List the files you changed, one per line..."
                      value={fileList}
                      onChange={(e) => setFileList(e.target.value)}
                      className="min-h-[200px]"
                    />
                  </div>
                </TabsContent>
              </Tabs>
            </CardContent>
          </Card>

          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <Settings className="w-5 h-5" />
                Generation Settings
              </CardTitle>
            </CardHeader>
            <CardContent className="space-y-4">
              <div>
                <Label htmlFor="template-type">Commit Message Template</Label>
                <Select value={templateType} onValueChange={setTemplateType}>
                  <SelectTrigger>
                    <SelectValue placeholder="Select template" />
                  </SelectTrigger>
                  <SelectContent>
                    {templates.map((template) => (
                      <SelectItem key={template.value} value={template.value}>
                        <div>
                          <div className="font-medium">{template.label}</div>
                          <div className="text-xs text-muted-foreground">
                            {template.description}
                          </div>
                        </div>
                      </SelectItem>
                    ))}
                  </SelectContent>
                </Select>
              </div>

              <div>
                <Label htmlFor="message-count">
                  Number of Messages: {messageCount[0]}
                </Label>
                <Slider
                  id="message-count"
                  min={1}
                  max={5}
                  step={1}
                  value={messageCount}
                  onValueChange={setMessageCount}
                  className="mt-2"
                />
              </div>

              <Button 
                onClick={handleGenerate} 
                disabled={!diffContent.trim() || isGenerating}
                className="w-full"
              >
                {isGenerating ? (
                  <>
                    <RefreshCw className="w-4 h-4 mr-2 animate-spin" />
                    Generating...
                  </>
                ) : (
                  <>
                    <Wand2 className="w-4 h-4 mr-2" />
                    Generate Messages
                  </>
                )}
              </Button>
            </CardContent>
          </Card>
        </div>

        {/* Output Section */}
        <div className="space-y-6">
          <Card>
            <CardHeader>
              <CardTitle className="flex items-center gap-2">
                <GitCommit className="w-5 h-5" />
                Generated Messages
              </CardTitle>
              <CardDescription>
                AI-generated commit messages based on your changes
              </CardDescription>
            </CardHeader>
            <CardContent>
              {generatedMessages.length > 0 ? (
                <div className="space-y-4">
                  {generatedMessages.map((msg, index) => (
                    <motion.div
                      key={index}
                      initial={{ opacity: 0, y: 20 }}
                      animate={{ opacity: 1, y: 0 }}
                      transition={{ delay: index * 0.1 }}
                      className="p-4 border rounded-lg hover:bg-muted/50 transition-colors"
                    >
                      <div className="flex items-start justify-between gap-3">
                        <div className="flex-1">
                          <div className="flex items-center gap-2 mb-2">
                            <Badge variant="secondary" className="text-xs">
                              {msg.type}
                            </Badge>
                          </div>
                          <code className="text-sm font-mono bg-muted px-2 py-1 rounded block mb-2">
                            {msg.message}
                          </code>
                          <p className="text-sm text-muted-foreground">
                            {msg.description}
                          </p>
                        </div>
                        <Button
                          variant="ghost"
                          size="sm"
                          onClick={() => handleCopy(msg.message, index)}
                          className="shrink-0"
                        >
                          {copiedIndex === index ? (
                            <Check className="w-4 h-4 text-green-600" />
                          ) : (
                            <Copy className="w-4 h-4" />
                          )}
                        </Button>
                      </div>
                    </motion.div>
                  ))}
                  
                  <div className="flex gap-2 pt-4 border-t">
                    <Button variant="outline" onClick={handleGenerate} className="flex-1">
                      <RefreshCw className="w-4 h-4 mr-2" />
                      Regenerate
                    </Button>
                    <Button variant="outline">
                      <Download className="w-4 h-4 mr-2" />
                      Export
                    </Button>
                  </div>
                </div>
              ) : (
                <div className="text-center py-12">
                  <GitCommit className="w-12 h-12 text-muted-foreground mx-auto mb-4" />
                  <h3 className="text-lg font-semibold mb-2">No messages generated yet</h3>
                  <p className="text-muted-foreground">
                    Add your code changes and click "Generate Messages" to get started
                  </p>
                </div>
              )}
            </CardContent>
          </Card>

          {/* Tips Card */}
          <Card>
            <CardHeader>
              <CardTitle className="text-lg">💡 Tips for Better Results</CardTitle>
            </CardHeader>
            <CardContent className="space-y-3">
              <div className="text-sm space-y-2">
                <p>• Include the complete git diff output for more accurate messages</p>
                <p>• Use descriptive file names and clear code changes</p>
                <p>• Choose the template that matches your project's conventions</p>
                <p>• Review and customize generated messages before committing</p>
              </div>
            </CardContent>
          </Card>
        </div>
      </div>
    </div>
  )
}

export default CommitGenerator

