# AutoCommit API Reference

*Complete API documentation for AutoCommit platform*

**Developed by Alqudimi Technology - All rights reserved**

## Table of Contents

1. [Authentication](#authentication)
2. [Base URL and Versioning](#base-url-and-versioning)
3. [Response Format](#response-format)
4. [Error Handling](#error-handling)
5. [Rate Limiting](#rate-limiting)
6. [Repositories API](#repositories-api)
7. [Commit Generation API](#commit-generation-api)
8. [Automation Rules API](#automation-rules-api)
9. [Reports API](#reports-api)
10. [Users API](#users-api)
11. [Webhooks](#webhooks)
12. [SDKs and Libraries](#sdks-and-libraries)

## Authentication

AutoCommit API uses JWT (JSON Web Tokens) for authentication. All API requests must include a valid JWT token in the Authorization header.

### Obtaining a Token

**Endpoint**: `POST /api/auth/login`

**Request Body**:
```json
{
  "username": "your_username",
  "password": "your_password"
}
```

**Response**:
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...",
  "expires_in": 3600,
  "token_type": "Bearer"
}
```

### Using the Token

Include the token in the Authorization header of all API requests:

```http
Authorization: Bearer eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9...
```

### Token Refresh

**Endpoint**: `POST /api/auth/refresh`

**Request Body**:
```json
{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGciOiJIUzI1NiJ9..."
}
```

## Base URL and Versioning

- **Base URL**: `https://api.autocommit.alqudimi.tech`
- **Current Version**: `v1`
- **Full Base URL**: `https://api.autocommit.alqudimi.tech/api/v1`

All endpoints documented below are relative to the full base URL.

## Response Format

All API responses follow a consistent JSON format:

### Success Response

```json
{
  "success": true,
  "data": {
    // Response data here
  },
  "message": "Operation completed successfully",
  "timestamp": "2024-01-15T10:30:00Z"
}
```

### Error Response

```json
{
  "success": false,
  "error": {
    "code": "VALIDATION_ERROR",
    "message": "Invalid input parameters",
    "details": {
      "field": "repository_url",
      "reason": "Invalid URL format"
    }
  },
  "timestamp": "2024-01-15T10:30:00Z"
}
```

## Error Handling

### HTTP Status Codes

- `200 OK`: Request successful
- `201 Created`: Resource created successfully
- `400 Bad Request`: Invalid request parameters
- `401 Unauthorized`: Authentication required
- `403 Forbidden`: Insufficient permissions
- `404 Not Found`: Resource not found
- `429 Too Many Requests`: Rate limit exceeded
- `500 Internal Server Error`: Server error

### Error Codes

| Code | Description |
|------|-------------|
| `VALIDATION_ERROR` | Request validation failed |
| `AUTHENTICATION_ERROR` | Authentication failed |
| `AUTHORIZATION_ERROR` | Insufficient permissions |
| `RESOURCE_NOT_FOUND` | Requested resource not found |
| `RATE_LIMIT_EXCEEDED` | API rate limit exceeded |
| `GITHUB_API_ERROR` | GitHub API integration error |
| `OPENAI_API_ERROR` | OpenAI API integration error |
| `INTERNAL_ERROR` | Internal server error |

## Rate Limiting

API requests are rate-limited to ensure fair usage:

- **Authenticated requests**: 1000 requests per hour
- **Unauthenticated requests**: 100 requests per hour
- **Commit generation**: 50 requests per hour

Rate limit headers are included in all responses:

```http
X-RateLimit-Limit: 1000
X-RateLimit-Remaining: 999
X-RateLimit-Reset: 1642248600
```

## Repositories API

### List Repositories

Get a list of all repositories for the authenticated user.

**Endpoint**: `GET /repositories`

**Query Parameters**:
- `page` (integer, optional): Page number (default: 1)
- `per_page` (integer, optional): Items per page (default: 20, max: 100)
- `status` (string, optional): Filter by status (`active`, `maintenance`, `archived`)
- `language` (string, optional): Filter by programming language

**Response**:
```json
{
  "success": true,
  "data": {
    "repositories": [
      {
        "id": 1,
        "name": "awesome-project",
        "full_name": "username/awesome-project",
        "description": "An awesome project description",
        "url": "https://github.com/username/awesome-project",
        "language": "JavaScript",
        "stars": 42,
        "forks": 7,
        "status": "active",
        "private": false,
        "automation_settings": {
          "auto_commit_messages": true,
          "auto_issue_management": true,
          "auto_pr_management": false,
          "weekly_reports": true
        },
        "last_commit": "2024-01-15T09:30:00Z",
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-15T10:30:00Z"
      }
    ],
    "pagination": {
      "page": 1,
      "per_page": 20,
      "total": 5,
      "pages": 1
    }
  }
}
```

### Get Repository

Get details of a specific repository.

**Endpoint**: `GET /repositories/{id}`

**Path Parameters**:
- `id` (integer): Repository ID

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "name": "awesome-project",
    "full_name": "username/awesome-project",
    "description": "An awesome project description",
    "url": "https://github.com/username/awesome-project",
    "language": "JavaScript",
    "stars": 42,
    "forks": 7,
    "status": "active",
    "private": false,
    "automation_settings": {
      "auto_commit_messages": true,
      "auto_issue_management": true,
      "auto_pr_management": false,
      "weekly_reports": true
    },
    "statistics": {
      "total_commits": 156,
      "contributors": 4,
      "open_issues": 3,
      "open_prs": 1
    },
    "last_commit": "2024-01-15T09:30:00Z",
    "created_at": "2024-01-01T00:00:00Z",
    "updated_at": "2024-01-15T10:30:00Z"
  }
}
```

### Add Repository

Add a new repository to AutoCommit.

**Endpoint**: `POST /repositories`

**Request Body**:
```json
{
  "url": "https://github.com/username/new-project",
  "automation_settings": {
    "auto_commit_messages": true,
    "auto_issue_management": false,
    "auto_pr_management": true,
    "weekly_reports": false
  }
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 2,
    "name": "new-project",
    "full_name": "username/new-project",
    "url": "https://github.com/username/new-project",
    "status": "active",
    "automation_settings": {
      "auto_commit_messages": true,
      "auto_issue_management": false,
      "auto_pr_management": true,
      "weekly_reports": false
    },
    "created_at": "2024-01-15T10:30:00Z"
  }
}
```

### Update Repository

Update repository settings.

**Endpoint**: `PUT /repositories/{id}`

**Path Parameters**:
- `id` (integer): Repository ID

**Request Body**:
```json
{
  "automation_settings": {
    "auto_commit_messages": false,
    "auto_issue_management": true,
    "auto_pr_management": true,
    "weekly_reports": true
  },
  "status": "maintenance"
}
```

### Delete Repository

Remove a repository from AutoCommit.

**Endpoint**: `DELETE /repositories/{id}`

**Path Parameters**:
- `id` (integer): Repository ID

**Response**:
```json
{
  "success": true,
  "message": "Repository removed successfully"
}
```

## Commit Generation API

### Generate Commit Messages

Generate AI-powered commit messages based on code changes.

**Endpoint**: `POST /commit/generate`

**Request Body**:
```json
{
  "diff": "diff --git a/src/components/Button.jsx b/src/components/Button.jsx\nindex 1234567..abcdefg 100644\n--- a/src/components/Button.jsx\n+++ b/src/components/Button.jsx\n@@ -1,5 +1,8 @@\n import React from 'react'\n+import PropTypes from 'prop-types'\n \n const Button = ({ children, onClick, variant = 'primary' }) => {\n+  if (!children) return null\n+\n   return (\n     <button\n       className={`btn btn-${variant}`}",
  "template": "conventional",
  "count": 3,
  "repository_id": 1
}
```

**Request Parameters**:
- `diff` (string): Git diff output or file changes description
- `template` (string): Message template (`conventional`, `angular`, `gitmoji`, `simple`)
- `count` (integer): Number of messages to generate (1-5, default: 3)
- `repository_id` (integer, optional): Repository ID for context

**Response**:
```json
{
  "success": true,
  "data": {
    "messages": [
      {
        "message": "feat(components): add PropTypes validation to Button component",
        "description": "Adds PropTypes validation and null check for children prop in Button component",
        "template": "conventional",
        "confidence": 0.95
      },
      {
        "message": "feat: improve Button component with PropTypes and validation",
        "description": "Enhances Button component with proper prop validation and safety checks",
        "template": "conventional",
        "confidence": 0.88
      },
      {
        "message": "feat(ui): add prop validation and safety checks to Button",
        "description": "Implements PropTypes validation and null check for better component reliability",
        "template": "conventional",
        "confidence": 0.82
      }
    ],
    "analysis": {
      "files_changed": 1,
      "lines_added": 3,
      "lines_removed": 0,
      "change_type": "feature",
      "complexity": "low"
    }
  }
}
```

### List Commit Templates

Get available commit message templates.

**Endpoint**: `GET /commit/templates`

**Response**:
```json
{
  "success": true,
  "data": {
    "templates": [
      {
        "id": "conventional",
        "name": "Conventional Commits",
        "description": "Standard conventional commit format with type prefixes",
        "format": "type(scope): description",
        "types": ["feat", "fix", "docs", "style", "refactor", "test", "chore"]
      },
      {
        "id": "angular",
        "name": "Angular Style",
        "description": "Angular team's commit message convention",
        "format": "type(scope): description\n\nbody\n\nfooter"
      },
      {
        "id": "gitmoji",
        "name": "Gitmoji",
        "description": "Emoji-based commit messages",
        "format": ":emoji: description"
      },
      {
        "id": "simple",
        "name": "Simple",
        "description": "Clear, concise descriptions without prefixes",
        "format": "description"
      }
    ]
  }
}
```

### Create Custom Template

Create a custom commit message template.

**Endpoint**: `POST /commit/templates`

**Request Body**:
```json
{
  "name": "Company Standard",
  "description": "Our company's commit message standard",
  "format": "[{type}] {scope}: {description}",
  "types": ["FEAT", "FIX", "DOCS", "STYLE", "REFACTOR", "TEST"],
  "example": "[FEAT] auth: add user login functionality"
}
```

## Automation Rules API

### List Automation Rules

Get all automation rules for the authenticated user.

**Endpoint**: `GET /automation/rules`

**Query Parameters**:
- `repository_id` (integer, optional): Filter by repository
- `type` (string, optional): Filter by rule type
- `active` (boolean, optional): Filter by active status

**Response**:
```json
{
  "success": true,
  "data": {
    "rules": [
      {
        "id": 1,
        "name": "Auto-assign reviewers",
        "description": "Automatically assign reviewers based on file changes",
        "type": "pr_reviewer_assignment",
        "repository_id": 1,
        "active": true,
        "conditions": {
          "file_patterns": ["src/components/**", "src/utils/**"],
          "branch_patterns": ["feature/*"]
        },
        "actions": {
          "assign_reviewers": ["john.doe", "jane.smith"],
          "add_labels": ["needs-review"]
        },
        "statistics": {
          "triggered_count": 15,
          "last_triggered": "2024-01-15T09:30:00Z"
        },
        "created_at": "2024-01-01T00:00:00Z",
        "updated_at": "2024-01-10T15:20:00Z"
      }
    ]
  }
}
```

### Create Automation Rule

Create a new automation rule.

**Endpoint**: `POST /automation/rules`

**Request Body**:
```json
{
  "name": "Auto-close issues",
  "description": "Automatically close issues when referenced in commits",
  "type": "issue_management",
  "repository_id": 1,
  "conditions": {
    "commit_patterns": ["fixes #", "closes #", "resolves #"]
  },
  "actions": {
    "close_issue": true,
    "add_comment": "This issue has been automatically closed by commit {commit_sha}"
  }
}
```

### Update Automation Rule

Update an existing automation rule.

**Endpoint**: `PUT /automation/rules/{id}`

**Path Parameters**:
- `id` (integer): Rule ID

**Request Body**:
```json
{
  "active": false,
  "conditions": {
    "file_patterns": ["src/**"],
    "branch_patterns": ["feature/*", "bugfix/*"]
  }
}
```

### Delete Automation Rule

Delete an automation rule.

**Endpoint**: `DELETE /automation/rules/{id}`

**Path Parameters**:
- `id` (integer): Rule ID

## Reports API

### List Reports

Get available reports for the authenticated user.

**Endpoint**: `GET /reports`

**Query Parameters**:
- `repository_id` (integer, optional): Filter by repository
- `type` (string, optional): Filter by report type
- `start_date` (string, optional): Filter by start date (ISO 8601)
- `end_date` (string, optional): Filter by end date (ISO 8601)

**Response**:
```json
{
  "success": true,
  "data": {
    "reports": [
      {
        "id": 1,
        "name": "Weekly Development Report",
        "type": "weekly",
        "repository_id": 1,
        "period": {
          "start_date": "2024-01-08T00:00:00Z",
          "end_date": "2024-01-14T23:59:59Z"
        },
        "status": "completed",
        "file_url": "https://api.autocommit.alqudimi.tech/reports/1/download",
        "file_size": 2048576,
        "format": "pdf",
        "created_at": "2024-01-15T00:00:00Z"
      }
    ]
  }
}
```

### Generate Report

Generate a new report.

**Endpoint**: `POST /reports/generate`

**Request Body**:
```json
{
  "name": "Custom Development Report",
  "type": "custom",
  "repository_ids": [1, 2, 3],
  "period": {
    "start_date": "2024-01-01T00:00:00Z",
    "end_date": "2024-01-31T23:59:59Z"
  },
  "format": "pdf",
  "sections": [
    "summary",
    "commit_analysis",
    "contributor_stats",
    "issue_tracking"
  ]
}
```

**Response**:
```json
{
  "success": true,
  "data": {
    "report_id": 2,
    "status": "generating",
    "estimated_completion": "2024-01-15T10:35:00Z"
  }
}
```

### Download Report

Download a generated report.

**Endpoint**: `GET /reports/{id}/download`

**Path Parameters**:
- `id` (integer): Report ID

**Response**: Binary file download

### Get Report Status

Check the status of a report generation.

**Endpoint**: `GET /reports/{id}/status`

**Path Parameters**:
- `id` (integer): Report ID

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 2,
    "status": "completed",
    "progress": 100,
    "file_url": "https://api.autocommit.alqudimi.tech/reports/2/download",
    "created_at": "2024-01-15T10:30:00Z",
    "completed_at": "2024-01-15T10:34:00Z"
  }
}
```

## Users API

### Get Current User

Get information about the authenticated user.

**Endpoint**: `GET /users/me`

**Response**:
```json
{
  "success": true,
  "data": {
    "id": 1,
    "username": "john.doe",
    "email": "john.doe@example.com",
    "full_name": "John Doe",
    "avatar_url": "https://github.com/johndoe.png",
    "github_username": "johndoe",
    "preferences": {
      "theme": "dark",
      "language": "en",
      "timezone": "UTC",
      "notifications": {
        "email": true,
        "slack": false
      }
    },
    "subscription": {
      "plan": "pro",
      "expires_at": "2024-12-31T23:59:59Z"
    },
    "created_at": "2024-01-01T00:00:00Z",
    "last_login": "2024-01-15T10:30:00Z"
  }
}
```

### Update User Profile

Update user profile information.

**Endpoint**: `PUT /users/me`

**Request Body**:
```json
{
  "full_name": "John Smith",
  "preferences": {
    "theme": "light",
    "notifications": {
      "email": false,
      "slack": true
    }
  }
}
```

### Update User Settings

Update user settings and preferences.

**Endpoint**: `PUT /users/me/settings`

**Request Body**:
```json
{
  "github_token": "new_github_token",
  "openai_api_key": "new_openai_key",
  "slack_webhook_url": "https://hooks.slack.com/services/new/webhook/url"
}
```

## Webhooks

AutoCommit supports webhooks to notify your applications about events.

### Webhook Events

Available webhook events:

- `repository.added`: New repository added
- `repository.updated`: Repository settings updated
- `repository.removed`: Repository removed
- `commit.generated`: Commit messages generated
- `automation.triggered`: Automation rule triggered
- `report.generated`: Report generation completed

### Webhook Payload

All webhook payloads follow this format:

```json
{
  "event": "commit.generated",
  "timestamp": "2024-01-15T10:30:00Z",
  "data": {
    "repository_id": 1,
    "commit_messages": [
      {
        "message": "feat: add new feature",
        "template": "conventional"
      }
    ]
  },
  "user_id": 1
}
```

### Setting Up Webhooks

**Endpoint**: `POST /webhooks`

**Request Body**:
```json
{
  "url": "https://your-app.com/webhooks/autocommit",
  "events": ["commit.generated", "automation.triggered"],
  "secret": "your_webhook_secret"
}
```

## SDKs and Libraries

### Official SDKs

- **Python**: `pip install autocommit-python`
- **JavaScript/Node.js**: `npm install autocommit-js`
- **Go**: `go get github.com/alqudimi-tech/autocommit-go`

### Python SDK Example

```python
from autocommit import AutoCommitClient

client = AutoCommitClient(api_key="your_api_key")

# Generate commit messages
messages = client.commit.generate(
    diff="your git diff here",
    template="conventional",
    count=3
)

# List repositories
repositories = client.repositories.list()

# Create automation rule
rule = client.automation.create_rule(
    name="Auto-assign reviewers",
    type="pr_reviewer_assignment",
    repository_id=1,
    conditions={"file_patterns": ["src/**"]},
    actions={"assign_reviewers": ["john.doe"]}
)
```

### JavaScript SDK Example

```javascript
import { AutoCommitClient } from 'autocommit-js';

const client = new AutoCommitClient({ apiKey: 'your_api_key' });

// Generate commit messages
const messages = await client.commit.generate({
  diff: 'your git diff here',
  template: 'conventional',
  count: 3
});

// List repositories
const repositories = await client.repositories.list();

// Create automation rule
const rule = await client.automation.createRule({
  name: 'Auto-assign reviewers',
  type: 'pr_reviewer_assignment',
  repositoryId: 1,
  conditions: { filePatterns: ['src/**'] },
  actions: { assignReviewers: ['john.doe'] }
});
```

---

*This API reference is maintained by Alqudimi Technology. For the latest updates and additional resources, visit our [developer portal](https://developers.alqudimi.tech/autocommit).*

