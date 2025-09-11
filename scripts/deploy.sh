#!/bin/bash

# AutoCommit Deployment Script
# Developed by Alqudimi Technology - All rights reserved

set -e

# Configuration
PROJECT_DIR="/opt/autocommit"
BACKUP_DIR="/opt/autocommit/backups"
DOCKER_COMPOSE_FILE="docker-compose.prod.yml"

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Logging functions
log() {
    echo -e "${GREEN}[$(date +'%Y-%m-%d %H:%M:%S')]${NC} $1"
}

error() {
    echo -e "${RED}[$(date +'%Y-%m-%d %H:%M:%S')] ERROR:${NC} $1" >&2
}

warning() {
    echo -e "${YELLOW}[$(date +'%Y-%m-%d %H:%M:%S')] WARNING:${NC} $1"
}

info() {
    echo -e "${BLUE}[$(date +'%Y-%m-%d %H:%M:%S')] INFO:${NC} $1"
}

# Help function
show_help() {
    cat << EOF
AutoCommit Deployment Script

Usage: $0 [OPTIONS] COMMAND

Commands:
    deploy      Deploy the application
    update      Update existing deployment
    rollback    Rollback to previous version
    backup      Create backup before deployment
    status      Check deployment status
    logs        Show application logs
    stop        Stop all services
    start       Start all services
    restart     Restart all services

Options:
    -h, --help          Show this help message
    -e, --env FILE      Environment file (default: .env)
    -f, --force         Force deployment without confirmation
    -b, --backup        Create backup before deployment
    --no-build          Skip building Docker images
    --no-migrate        Skip database migrations

Examples:
    $0 deploy                   # Deploy with confirmation
    $0 deploy --force           # Deploy without confirmation
    $0 update --backup          # Update with backup
    $0 rollback                 # Rollback to previous version

EOF
}

# Check prerequisites
check_prerequisites() {
    log "Checking prerequisites..."
    
    # Check if Docker is installed
    if ! command -v docker >/dev/null 2>&1; then
        error "Docker is not installed"
        exit 1
    fi
    
    # Check if Docker Compose is installed
    if ! command -v docker-compose >/dev/null 2>&1; then
        error "Docker Compose is not installed"
        exit 1
    fi
    
    # Check if .env file exists
    if [[ ! -f "$ENV_FILE" ]]; then
        error "Environment file $ENV_FILE not found"
        exit 1
    fi
    
    log "Prerequisites check passed"
}

# Create backup
create_backup() {
    log "Creating backup..."
    
    if [[ -f "$PROJECT_DIR/scripts/backup.sh" ]]; then
        bash "$PROJECT_DIR/scripts/backup.sh"
        log "Backup created successfully"
    else
        warning "Backup script not found, skipping backup"
    fi
}

# Build Docker images
build_images() {
    if [[ "$NO_BUILD" == "true" ]]; then
        log "Skipping Docker image build"
        return
    fi
    
    log "Building Docker images..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" build --no-cache
    log "Docker images built successfully"
}

# Deploy application
deploy_application() {
    log "Deploying AutoCommit application..."
    
    # Stop existing services
    log "Stopping existing services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" down || true
    
    # Build images
    build_images
    
    # Start services
    log "Starting services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d
    
    # Wait for services to be ready
    log "Waiting for services to be ready..."
    sleep 30
    
    # Check service health
    check_health
    
    log "Deployment completed successfully!"
}

# Update application
update_application() {
    log "Updating AutoCommit application..."
    
    # Create backup if requested
    if [[ "$CREATE_BACKUP" == "true" ]]; then
        create_backup
    fi
    
    # Pull latest changes
    log "Pulling latest changes..."
    git pull origin main
    
    # Build and restart services
    build_images
    
    log "Restarting services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d --force-recreate
    
    # Wait for services to be ready
    log "Waiting for services to be ready..."
    sleep 30
    
    # Check service health
    check_health
    
    log "Update completed successfully!"
}

# Check service health
check_health() {
    log "Checking service health..."
    
    # Check backend health
    for i in {1..10}; do
        if curl -f http://localhost:5000/health >/dev/null 2>&1; then
            log "Backend service is healthy"
            break
        else
            if [[ $i -eq 10 ]]; then
                error "Backend service health check failed"
                return 1
            fi
            log "Waiting for backend service... (attempt $i/10)"
            sleep 10
        fi
    done
    
    # Check frontend
    if curl -f http://localhost:3000/health >/dev/null 2>&1; then
        log "Frontend service is healthy"
    else
        warning "Frontend service health check failed"
    fi
    
    log "Health check completed"
}

# Show deployment status
show_status() {
    log "AutoCommit Deployment Status"
    echo "================================"
    
    # Docker services status
    echo -e "\n${BLUE}Docker Services:${NC}"
    docker-compose -f "$DOCKER_COMPOSE_FILE" ps
    
    # Service health
    echo -e "\n${BLUE}Service Health:${NC}"
    
    # Backend health
    if curl -f http://localhost:5000/health >/dev/null 2>&1; then
        echo -e "Backend: ${GREEN}Healthy${NC}"
    else
        echo -e "Backend: ${RED}Unhealthy${NC}"
    fi
    
    # Frontend health
    if curl -f http://localhost:3000/health >/dev/null 2>&1; then
        echo -e "Frontend: ${GREEN}Healthy${NC}"
    else
        echo -e "Frontend: ${RED}Unhealthy${NC}"
    fi
    
    # Disk usage
    echo -e "\n${BLUE}Disk Usage:${NC}"
    df -h "$PROJECT_DIR"
    
    # Docker images
    echo -e "\n${BLUE}Docker Images:${NC}"
    docker images | grep autocommit
}

# Show logs
show_logs() {
    log "Showing application logs..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" logs -f --tail=100
}

# Stop services
stop_services() {
    log "Stopping AutoCommit services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" down
    log "Services stopped successfully"
}

# Start services
start_services() {
    log "Starting AutoCommit services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" up -d
    log "Services started successfully"
}

# Restart services
restart_services() {
    log "Restarting AutoCommit services..."
    docker-compose -f "$DOCKER_COMPOSE_FILE" restart
    log "Services restarted successfully"
}

# Rollback deployment
rollback_deployment() {
    log "Rolling back AutoCommit deployment..."
    
    # Find latest backup
    LATEST_BACKUP=$(ls -t "$BACKUP_DIR"/autocommit_files_*.tar.gz 2>/dev/null | head -1)
    
    if [[ -z "$LATEST_BACKUP" ]]; then
        error "No backup found for rollback"
        exit 1
    fi
    
    log "Using backup: $LATEST_BACKUP"
    
    # Stop services
    stop_services
    
    # Restore files
    log "Restoring application files..."
    tar -xzf "$LATEST_BACKUP" -C "$PROJECT_DIR"
    
    # Start services
    start_services
    
    log "Rollback completed successfully"
}

# Confirmation prompt
confirm_action() {
    if [[ "$FORCE" == "true" ]]; then
        return 0
    fi
    
    echo -e "${YELLOW}Are you sure you want to $1? (y/N)${NC}"
    read -r response
    case "$response" in
        [yY][eE][sS]|[yY]) 
            return 0
            ;;
        *)
            log "Operation cancelled"
            exit 0
            ;;
    esac
}

# Parse command line arguments
ENV_FILE=".env"
FORCE="false"
CREATE_BACKUP="false"
NO_BUILD="false"
NO_MIGRATE="false"

while [[ $# -gt 0 ]]; do
    case $1 in
        -h|--help)
            show_help
            exit 0
            ;;
        -e|--env)
            ENV_FILE="$2"
            shift 2
            ;;
        -f|--force)
            FORCE="true"
            shift
            ;;
        -b|--backup)
            CREATE_BACKUP="true"
            shift
            ;;
        --no-build)
            NO_BUILD="true"
            shift
            ;;
        --no-migrate)
            NO_MIGRATE="true"
            shift
            ;;
        deploy|update|rollback|backup|status|logs|stop|start|restart)
            COMMAND="$1"
            shift
            ;;
        *)
            error "Unknown option: $1"
            show_help
            exit 1
            ;;
    esac
done

# Check if command is provided
if [[ -z "$COMMAND" ]]; then
    error "No command provided"
    show_help
    exit 1
fi

# Change to project directory
cd "$PROJECT_DIR"

# Check prerequisites
check_prerequisites

# Execute command
case "$COMMAND" in
    deploy)
        confirm_action "deploy the application"
        deploy_application
        ;;
    update)
        confirm_action "update the application"
        update_application
        ;;
    rollback)
        confirm_action "rollback the deployment"
        rollback_deployment
        ;;
    backup)
        create_backup
        ;;
    status)
        show_status
        ;;
    logs)
        show_logs
        ;;
    stop)
        confirm_action "stop all services"
        stop_services
        ;;
    start)
        start_services
        ;;
    restart)
        confirm_action "restart all services"
        restart_services
        ;;
    *)
        error "Unknown command: $COMMAND"
        show_help
        exit 1
        ;;
esac

