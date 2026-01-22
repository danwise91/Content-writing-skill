#!/bin/bash
# Installation script for content-writing skill

set -e

echo "🚀 Installing Content Writing Skill for Claude Code"
echo ""

# Check if Python is installed
if ! command -v python3 &> /dev/null; then
    echo "❌ Python 3 is not installed. Please install Python 3.7 or higher."
    exit 1
fi

echo "✓ Python 3 found"

# Install Python dependencies
echo ""
echo "📦 Installing Python dependencies..."
pip install -r requirements.txt --break-system-packages

echo ""
echo "✅ Installation complete!"
echo ""
echo "🎯 Quick Start:"
echo "   In Claude Code, say: 'Help me write content for [platform]'"
echo ""
echo "📚 For detailed documentation, see README.md"
echo ""
