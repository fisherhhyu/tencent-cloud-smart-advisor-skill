#!/bin/bash
# Update script for Tencent Cloud Smart Advisor skill
# Usage: ./update.sh

set -e

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Configuration
SKILL_NAME="tencent-cloud-smart-advisor-skill"
REPO_URL="https://github.com/fisherhhyu/tencent-cloud-smart-advisor-skill"
GITHUB_API="https://api.github.com/repos/fisherhhyu/tencent-cloud-smart-advisor-skill/releases/latest"
INSTALL_DIR="${OPENCLAW_SKILLS_DIR:-$HOME/.openclaw/skills}"
TEMP_DIR="/tmp/${SKILL_NAME}-update"

echo -e "${BLUE}========================================${NC}"
echo -e "${BLUE}  Skill Update Script${NC}"
echo -e "${BLUE}  ${SKILL_NAME}${NC}"
echo -e "${BLUE}========================================${NC}"
echo ""

# Step 1: Check current version
echo -e "${BLUE}[1/6]${NC} Checking current version..."
CURRENT_VERSION="unknown"

if [ -f "$INSTALL_DIR/${SKILL_NAME}.skill" ]; then
    echo -e "${GREEN}✓${NC} Found installed version"
else
    echo -e "${YELLOW}!${NC} Skill not installed yet"
    echo "This script can only update an existing installation."
    echo "For first-time installation, see README.md"
    exit 1
fi

# Step 2: Get latest version from GitHub
echo ""
echo -e "${BLUE}[2/6]${NC} Checking for updates..."
LATEST_VERSION=$(curl -s "$GITHUB_API" | grep '"tag_name"' | head -1 | cut -d'"' -f4)

if [ -z "$LATEST_VERSION" ]; then
    echo -e "${RED}✗${NC} Failed to get latest version from GitHub"
    echo "Please check your internet connection or GitHub status."
    exit 1
fi

echo -e "${GREEN}✓${NC} Latest version: ${LATEST_VERSION}"

# Step 3: Check if update is needed
echo ""
echo -e "${BLUE}[3/6]${NC} Checking if update is needed..."

if [ "$CURRENT_VERSION" = "$LATEST_VERSION" ]; then
    echo -e "${GREEN}✓${NC} You already have the latest version!"
    echo "Current version: ${CURRENT_VERSION}"
    echo "Latest version:  ${LATEST_VERSION}"
    echo ""
    echo "No update needed. Exiting."
    exit 0
fi

echo -e "${YELLOW}!${NC} Update available!"
echo "Current version: ${CURRENT_VERSION}"
echo "Latest version:  ${LATEST_VERSION}"

# Ask for confirmation
echo ""
read -p "Do you want to update to ${LATEST_VERSION}? (yes/no): " -n 1 -r
echo
if [[ ! $REPLY =~ ^[Yy][Ee][Ss]$ ]]; then
    echo "Update cancelled by user."
    exit 0
fi

# Step 4: Download the latest .skill file
echo ""
echo -e "${BLUE}[4/6]${NC} Downloading latest version..."

# Create temp directory
mkdir -p "$TEMP_DIR"
cd "$TEMP_DIR"

# Download from GitHub
DOWNLOAD_URL="${REPO_URL}/releases/download/${LATEST_VERSION}/${SKILL_NAME}.skill"

if curl -fsSL "$DOWNLOAD_URL" -o "${SKILL_NAME}.skill"; then
    echo -e "${GREEN}✓${NC} Downloaded ${SKILL_NAME}.skill"
else
    echo -e "${RED}✗${NC} Failed to download ${SKILL_NAME}.skill"
    echo "Please check: ${DOWNLOAD_URL}"
    exit 1
fi

# Verify the file
if [ ! -f "${SKILL_NAME}.skill" ]; then
    echo -e "${RED}✗${NC} Downloaded file not found"
    exit 1
fi

# Step 5: Backup old version and install new version
echo ""
echo -e "${BLUE}[5/6]${NC} Installing new version..."

# Create backup directory
BACKUP_DIR="${INSTALL_DIR}/backups"
mkdir -p "$BACKUP_DIR"

# Backup old version
BACKUP_FILE="${BACKUP_DIR}/${SKILL_NAME}.backup.$(date +%Y%m%d-%H%M%S).skill"
if [ -f "$INSTALL_DIR/${SKILL_NAME}.skill" ]; then
    cp "$INSTALL_DIR/${SKILL_NAME}.skill" "$BACKUP_FILE"
    echo -e "${GREEN}✓${NC} Backed up old version to: ${BACKUP_FILE}"
fi

# Install new version
cp "${SKILL_NAME}.skill" "$INSTALL_DIR/"
echo -e "${GREEN}✓${NC} Installed new version"

# Verify installation
if [ -f "$INSTALL_DIR/${SKILL_NAME}.skill" ]; then
    echo -e "${GREEN}✓${NC} Installation verified"
else
    echo -e "${RED}✗${NC} Installation failed!"
    echo "Restoring backup..."
    cp "$BACKUP_FILE" "$INSTALL_DIR/${SKILL_NAME}.skill"
    exit 1
fi

# Step 6: Restart OpenClaw
echo ""
echo -e "${BLUE}[6/6]${NC} Restarting OpenClaw..."

if command -v systemctl &> /dev/null && systemctl is-active --quiet openclaw; then
    sudo systemctl restart openclaw
    echo -e "${GREEN}✓${NC} OpenClaw restarted via systemctl"
elif pgrep -f "openclaw" > /dev/null; then
    echo -e "${YELLOW}!${NC} OpenClaw is running, but could not auto-restart"
    echo "Please restart OpenClaw manually:"
    echo "  sudo systemctl restart openclaw"
    echo "  or stop and start OpenClaw manually"
else
    echo -e "${YELLOW}!${NC} OpenClaw is not running"
    echo "Start it to load the updated skill"
fi

# Cleanup
echo ""
echo -e "${BLUE}Cleaning up...${NC}"
rm -rf "$TEMP_DIR"
echo -e "${GREEN}✓${NC} Cleanup complete"

# Done
echo ""
echo -e "${GREEN}========================================${NC}"
echo -e "${GREEN}  Update Complete!${NC}"
echo -e "${GREEN}========================================${NC}"
echo ""
echo "Updated from: ${CURRENT_VERSION}"
echo "Updated to:   ${LATEST_VERSION}"
echo ""
echo "Backup saved: ${BACKUP_FILE}"
echo ""
echo "To rollback if needed:"
echo "  cp ${BACKUP_FILE} ${INSTALL_DIR}/${SKILL_NAME}.skill"
echo "  Restart OpenClaw"
echo ""
