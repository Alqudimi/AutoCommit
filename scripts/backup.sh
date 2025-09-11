#!/bin/bash

# AutoCommit Backup Script
# Developed by Alqudimi Technology - All rights reserved

set -e

# Configuration
BACKUP_DIR="/opt/autocommit/backups"
DATE=$(date +%Y%m%d_%H%M%S)
DB_NAME="autocommit"
DB_USER="autocommit"
DB_HOST="localhost"
RETENTION_DAYS=30

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
NC='\033[0m' # No Color

# Logging function
log() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[$(date +'%Y-%m-%d %H:%M:%S')] ERROR:${NC} $1" >&2
}

warning() {
    echo -e "${YELLOW}[$(date +'%Y-%m-%d %H:%M:%S')] WARNING:${NC} $1"
}

# Create backup directory if it doesn't exist
mkdir -p "$BACKUP_DIR"

log "Starting AutoCommit backup process..."

# Database backup
log "Creating database backup..."
if pg_dump -h "$DB_HOST" -U "$DB_USER" -d "$DB_NAME" > "$BACKUP_DIR/autocommit_db_$DATE.sql"; then
    log "Database backup created successfully"
    
    # Compress database backup
    if gzip "$BACKUP_DIR/autocommit_db_$DATE.sql"; then
        log "Database backup compressed successfully"
    else
        error "Failed to compress database backup"
        exit 1
    fi
else
    error "Failed to create database backup"
    exit 1
fi

# Application files backup
log "Creating application files backup..."
if tar -czf "$BACKUP_DIR/autocommit_files_$DATE.tar.gz" \
    --exclude='node_modules' \
    --exclude='venv' \
    --exclude='__pycache__' \
    --exclude='.git' \
    --exclude='logs' \
    --exclude='backups' \
    -C /opt/autocommit .; then
    log "Application files backup created successfully"
else
    error "Failed to create application files backup"
    exit 1
fi

# Configuration backup
log "Creating configuration backup..."
if tar -czf "$BACKUP_DIR/autocommit_config_$DATE.tar.gz" \
    /etc/nginx/sites-available/autocommit \
    /etc/systemd/system/autocommit.service \
    /opt/autocommit/.env 2>/dev/null; then
    log "Configuration backup created successfully"
else
    warning "Some configuration files may not exist, backup may be incomplete"
fi

# Calculate backup sizes
DB_SIZE=$(du -h "$BACKUP_DIR/autocommit_db_$DATE.sql.gz" | cut -f1)
FILES_SIZE=$(du -h "$BACKUP_DIR/autocommit_files_$DATE.tar.gz" | cut -f1)
CONFIG_SIZE=$(du -h "$BACKUP_DIR/autocommit_config_$DATE.tar.gz" 2>/dev/null | cut -f1 || echo "N/A")

log "Backup sizes:"
log "  Database: $DB_SIZE"
log "  Files: $FILES_SIZE"
log "  Config: $CONFIG_SIZE"

# Clean up old backups
log "Cleaning up old backups (older than $RETENTION_DAYS days)..."
DELETED_COUNT=$(find "$BACKUP_DIR" -name "autocommit_*" -type f -mtime +$RETENTION_DAYS -delete -print | wc -l)
log "Deleted $DELETED_COUNT old backup files"

# Verify backups
log "Verifying backup integrity..."
if gzip -t "$BACKUP_DIR/autocommit_db_$DATE.sql.gz" && \
   tar -tzf "$BACKUP_DIR/autocommit_files_$DATE.tar.gz" >/dev/null; then
    log "Backup verification successful"
else
    error "Backup verification failed"
    exit 1
fi

# Generate backup report
TOTAL_SIZE=$(du -sh "$BACKUP_DIR" | cut -f1)
BACKUP_COUNT=$(ls -1 "$BACKUP_DIR"/autocommit_* | wc -l)

cat > "$BACKUP_DIR/backup_report_$DATE.txt" << EOF
AutoCommit Backup Report
========================
Date: $(date)
Backup ID: $DATE

Files Created:
- Database: autocommit_db_$DATE.sql.gz ($DB_SIZE)
- Application Files: autocommit_files_$DATE.tar.gz ($FILES_SIZE)
- Configuration: autocommit_config_$DATE.tar.gz ($CONFIG_SIZE)

Statistics:
- Total backup directory size: $TOTAL_SIZE
- Total backup files: $BACKUP_COUNT
- Retention period: $RETENTION_DAYS days
- Files deleted: $DELETED_COUNT

Status: SUCCESS
EOF

log "Backup completed successfully!"
log "Backup files:"
log "  - $BACKUP_DIR/autocommit_db_$DATE.sql.gz"
log "  - $BACKUP_DIR/autocommit_files_$DATE.tar.gz"
log "  - $BACKUP_DIR/autocommit_config_$DATE.tar.gz"
log "  - $BACKUP_DIR/backup_report_$DATE.txt"

# Optional: Send notification (uncomment if needed)
# if command -v mail >/dev/null 2>&1; then
#     echo "AutoCommit backup completed successfully on $(hostname) at $(date)" | \
#         mail -s "AutoCommit Backup Success" admin@yourdomain.com
# fi

exit 0

