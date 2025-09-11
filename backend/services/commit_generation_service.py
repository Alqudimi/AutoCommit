"""
Commit message generation service for AutoCommit application.
Developed by Alqudimi Technology - All rights reserved.
"""

import os
import openai
from typing import List, Dict, Optional
import re
import logging
import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
from models import CommitTemplate

logger = logging.getLogger(__name__)

class CommitGenerationService:
    """Service for generating intelligent commit messages."""
    
    def __init__(self):
        """Initialize the commit generation service."""
        self.openai_client = openai.OpenAI(
            api_key=os.environ.get('OPENAI_API_KEY'),
            base_url=os.environ.get('OPENAI_API_BASE', 'https://api.openai.com/v1')
        )
    
    def analyze_code_changes(self, diff_content: str, file_paths: List[str]) -> Dict:
        """Analyze code changes to understand the context."""
        analysis = {
            'change_type': self._detect_change_type(diff_content, file_paths),
            'affected_files': file_paths,
            'file_types': self._get_file_types(file_paths),
            'scope': self._determine_scope(file_paths),
            'complexity': self._assess_complexity(diff_content),
            'keywords': self._extract_keywords(diff_content)
        }
        
        return analysis
    
    def generate_commit_messages(self, diff_content: str, file_paths: List[str], 
                               template_type: str = 'conventional', 
                               count: int = 3) -> List[Dict]:
        """Generate multiple commit message suggestions."""
        try:
            # Analyze the changes
            analysis = self.analyze_code_changes(diff_content, file_paths)
            
            # Generate messages using OpenAI
            messages = self._generate_with_ai(diff_content, file_paths, analysis, template_type, count)
            
            # Format messages according to template
            formatted_messages = []
            for message in messages:
                formatted = self._format_message(message, template_type, analysis)
                formatted_messages.append({
                    'message': formatted['title'],
                    'description': formatted.get('description', ''),
                    'type': analysis['change_type'],
                    'scope': analysis['scope'],
                    'confidence': self._calculate_confidence(message, analysis)
                })
            
            return formatted_messages
        
        except Exception as e:
            logger.error(f"Error generating commit messages: {e}")
            return self._generate_fallback_messages(analysis if 'analysis' in locals() else {})
    
    def _detect_change_type(self, diff_content: str, file_paths: List[str]) -> str:
        """Detect the type of change based on diff and file paths."""
        # Check for specific patterns
        if any('test' in path.lower() for path in file_paths):
            return 'test'
        
        if any(path.endswith(('.md', '.txt', '.rst')) for path in file_paths):
            return 'docs'
        
        if any(path.endswith(('.css', '.scss', '.sass', '.less')) for path in file_paths):
            return 'style'
        
        # Check diff content for patterns
        if re.search(r'^\+.*fix|bug|error|issue', diff_content, re.MULTILINE | re.IGNORECASE):
            return 'fix'
        
        if re.search(r'^\+.*add|new|create|implement', diff_content, re.MULTILINE | re.IGNORECASE):
            return 'feat'
        
        if re.search(r'^\+.*refactor|restructure|reorganize', diff_content, re.MULTILINE | re.IGNORECASE):
            return 'refactor'
        
        if re.search(r'^\+.*performance|optimize|speed', diff_content, re.MULTILINE | re.IGNORECASE):
            return 'perf'
        
        # Default to feat for new additions, fix for modifications
        additions = len(re.findall(r'^\+', diff_content, re.MULTILINE))
        deletions = len(re.findall(r'^\-', diff_content, re.MULTILINE))
        
        if additions > deletions * 2:
            return 'feat'
        elif deletions > additions:
            return 'refactor'
        else:
            return 'fix'
    
    def _get_file_types(self, file_paths: List[str]) -> List[str]:
        """Get file types from file paths."""
        extensions = set()
        for path in file_paths:
            if '.' in path:
                ext = path.split('.')[-1].lower()
                extensions.add(ext)
        return list(extensions)
    
    def _determine_scope(self, file_paths: List[str]) -> str:
        """Determine the scope of changes."""
        # Extract common directory or module
        if not file_paths:
            return ''
        
        # Find common path prefix
        common_parts = []
        if len(file_paths) > 1:
            path_parts = [path.split('/') for path in file_paths]
            min_length = min(len(parts) for parts in path_parts)
            
            for i in range(min_length):
                if all(parts[i] == path_parts[0][i] for parts in path_parts):
                    common_parts.append(path_parts[0][i])
                else:
                    break
        
        if common_parts:
            return common_parts[-1]  # Last common directory
        
        # If no common path, use the directory of the first file
        first_path = file_paths[0]
        if '/' in first_path:
            return first_path.split('/')[-2] if first_path.count('/') > 0 else ''
        
        return ''
    
    def _assess_complexity(self, diff_content: str) -> str:
        """Assess the complexity of changes."""
        lines_changed = len(diff_content.split('\n'))
        
        if lines_changed < 10:
            return 'simple'
        elif lines_changed < 50:
            return 'moderate'
        else:
            return 'complex'
    
    def _extract_keywords(self, diff_content: str) -> List[str]:
        """Extract relevant keywords from diff content."""
        # Common programming keywords and patterns
        keywords = []
        
        # Function/method names
        function_matches = re.findall(r'def\s+(\w+)|function\s+(\w+)|class\s+(\w+)', diff_content, re.IGNORECASE)
        for match in function_matches:
            keywords.extend([word for word in match if word])
        
        # Variable names (simple heuristic)
        var_matches = re.findall(r'^\+.*?(\w+)\s*=', diff_content, re.MULTILINE)
        keywords.extend(var_matches[:5])  # Limit to first 5
        
        return list(set(keywords))[:10]  # Return unique keywords, max 10
    
    def _generate_with_ai(self, diff_content: str, file_paths: List[str], 
                         analysis: Dict, template_type: str, count: int) -> List[str]:
        """Generate commit messages using OpenAI."""
        try:
            # Prepare the prompt
            prompt = self._build_prompt(diff_content, file_paths, analysis, template_type)
            
            response = self.openai_client.chat.completions.create(
                model="gpt-3.5-turbo",
                messages=[
                    {"role": "system", "content": "You are an expert software developer who writes clear, concise commit messages following best practices."},
                    {"role": "user", "content": prompt}
                ],
                max_tokens=500,
                temperature=0.7,
                n=count
            )
            
            messages = []
            for choice in response.choices:
                content = choice.message.content.strip()
                # Extract individual messages if multiple are returned
                lines = [line.strip() for line in content.split('\n') if line.strip()]
                messages.extend(lines[:count])  # Limit to requested count
            
            return messages[:count]
        
        except Exception as e:
            logger.error(f"Error calling OpenAI API: {e}")
            return self._generate_rule_based_messages(analysis, count)
    
    def _build_prompt(self, diff_content: str, file_paths: List[str], 
                     analysis: Dict, template_type: str) -> str:
        """Build the prompt for OpenAI."""
        # Truncate diff if too long
        max_diff_length = 2000
        if len(diff_content) > max_diff_length:
            diff_content = diff_content[:max_diff_length] + "\n... (truncated)"
        
        prompt = f"""
Analyze the following code changes and generate appropriate commit messages.

Files changed: {', '.join(file_paths)}
Change type detected: {analysis['change_type']}
Scope: {analysis['scope']}
File types: {', '.join(analysis['file_types'])}

Code diff:
```
{diff_content}
```

Generate 3 different commit messages following the {template_type} format:
- Keep messages concise (50 characters or less for title)
- Use present tense
- Be specific about what changed
- Follow conventional commit format if specified

Return only the commit messages, one per line.
"""
        
        return prompt
    
    def _generate_rule_based_messages(self, analysis: Dict, count: int) -> List[str]:
        """Generate commit messages using rule-based approach as fallback."""
        change_type = analysis.get('change_type', 'feat')
        scope = analysis.get('scope', '')
        file_types = analysis.get('file_types', [])
        
        templates = [
            f"{change_type}({scope}): update {', '.join(file_types[:2])} files" if scope else f"{change_type}: update {', '.join(file_types[:2])} files",
            f"{change_type}: modify {len(analysis.get('affected_files', []))} files",
            f"{change_type}({scope}): implement changes" if scope else f"{change_type}: implement changes"
        ]
        
        return templates[:count]
    
    def _format_message(self, message: str, template_type: str, analysis: Dict) -> Dict:
        """Format message according to template type."""
        if template_type == 'conventional':
            # Ensure conventional commit format
            if not re.match(r'^(feat|fix|docs|style|refactor|test|chore|perf|ci|build)(\(.+\))?: .+', message):
                change_type = analysis.get('change_type', 'feat')
                scope = analysis.get('scope', '')
                scope_part = f"({scope})" if scope else ""
                
                # Clean the message
                clean_message = re.sub(r'^(feat|fix|docs|style|refactor|test|chore|perf|ci|build)(\(.+\))?: ?', '', message)
                message = f"{change_type}{scope_part}: {clean_message}"
        
        # Split into title and description if needed
        lines = message.split('\n')
        title = lines[0]
        description = '\n'.join(lines[1:]) if len(lines) > 1 else ''
        
        return {
            'title': title,
            'description': description
        }
    
    def _calculate_confidence(self, message: str, analysis: Dict) -> float:
        """Calculate confidence score for generated message."""
        score = 0.5  # Base score
        
        # Check if message contains relevant keywords
        keywords = analysis.get('keywords', [])
        for keyword in keywords:
            if keyword.lower() in message.lower():
                score += 0.1
        
        # Check message length (optimal range)
        if 20 <= len(message) <= 50:
            score += 0.2
        
        # Check if follows conventional format
        if re.match(r'^(feat|fix|docs|style|refactor|test|chore|perf|ci|build)(\(.+\))?: .+', message):
            score += 0.2
        
        return min(score, 1.0)
    
    def _generate_fallback_messages(self, analysis: Dict) -> List[Dict]:
        """Generate fallback messages when AI generation fails."""
        return [
            {
                'message': 'feat: update code',
                'description': 'Automated commit message generation',
                'type': 'feat',
                'scope': '',
                'confidence': 0.3
            },
            {
                'message': 'fix: resolve issues',
                'description': 'Automated commit message generation',
                'type': 'fix',
                'scope': '',
                'confidence': 0.3
            },
            {
                'message': 'chore: update files',
                'description': 'Automated commit message generation',
                'type': 'chore',
                'scope': '',
                'confidence': 0.3
            }
        ]

