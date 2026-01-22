#!/usr/bin/env python3
"""
Manage LinkedIn copywriting style files.
"""
import os
import sys
import json
from pathlib import Path

SKILL_DIR = Path(__file__).parent.parent
STYLES_DIR = SKILL_DIR / "styles"

def init_styles_directory():
    """Ensure styles directory exists."""
    STYLES_DIR.mkdir(exist_ok=True)
    
def list_styles():
    """List all available style files."""
    init_styles_directory()
    
    style_files = list(STYLES_DIR.glob("*.md"))
    
    if not style_files:
        print(json.dumps({
            "status": "success",
            "styles": [],
            "message": "No style files found. Create your first style!"
        }))
        return
    
    styles = []
    for style_file in sorted(style_files):
        # Read first few lines to get a preview
        with open(style_file, 'r', encoding='utf-8') as f:
            lines = f.readlines()
            preview = ''.join(lines[:3]).strip()[:100]
        
        styles.append({
            "name": style_file.stem,
            "filename": style_file.name,
            "preview": preview + "..." if len(preview) == 100 else preview
        })
    
    print(json.dumps({
        "status": "success",
        "styles": styles,
        "count": len(styles)
    }))

def get_active_style():
    """Get the currently active style."""
    config_file = SKILL_DIR / "active_style.txt"
    
    if config_file.exists():
        with open(config_file, 'r') as f:
            active_style = f.read().strip()
            if active_style and (STYLES_DIR / f"{active_style}.md").exists():
                return active_style
    
    # Default to "default" if no active style set
    return "default"

def set_active_style(style_name):
    """Set the active style."""
    style_file = STYLES_DIR / f"{style_name}.md"
    
    if not style_file.exists():
        print(json.dumps({
            "status": "error",
            "message": f"Style '{style_name}' does not exist"
        }))
        sys.exit(1)
    
    config_file = SKILL_DIR / "active_style.txt"
    with open(config_file, 'w') as f:
        f.write(style_name)
    
    print(json.dumps({
        "status": "success",
        "message": f"Active style set to '{style_name}'"
    }))

def create_style(style_name, content):
    """Create a new style file."""
    init_styles_directory()
    
    # Sanitize filename
    safe_name = "".join(c for c in style_name if c.isalnum() or c in (' ', '-', '_')).strip()
    safe_name = safe_name.replace(' ', '_').lower()
    
    style_file = STYLES_DIR / f"{safe_name}.md"
    
    if style_file.exists():
        print(json.dumps({
            "status": "error",
            "message": f"Style '{safe_name}' already exists. Use update command to modify it."
        }))
        sys.exit(1)
    
    with open(style_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(json.dumps({
        "status": "success",
        "message": f"Style '{safe_name}' created successfully",
        "filename": safe_name
    }))

def update_style(style_name, content):
    """Update an existing style file."""
    style_file = STYLES_DIR / f"{style_name}.md"
    
    if not style_file.exists():
        print(json.dumps({
            "status": "error",
            "message": f"Style '{style_name}' does not exist. Use create command to add it."
        }))
        sys.exit(1)
    
    # Backup the existing file
    backup_file = STYLES_DIR / f"{style_name}.md.backup"
    with open(style_file, 'r', encoding='utf-8') as f:
        backup_content = f.read()
    with open(backup_file, 'w', encoding='utf-8') as f:
        f.write(backup_content)
    
    # Write new content
    with open(style_file, 'w', encoding='utf-8') as f:
        f.write(content)
    
    print(json.dumps({
        "status": "success",
        "message": f"Style '{style_name}' updated successfully. Backup saved as {style_name}.md.backup"
    }))

def read_style(style_name):
    """Read and return a style file's content."""
    style_file = STYLES_DIR / f"{style_name}.md"
    
    if not style_file.exists():
        print(json.dumps({
            "status": "error",
            "message": f"Style '{style_name}' does not exist"
        }))
        sys.exit(1)
    
    with open(style_file, 'r', encoding='utf-8') as f:
        content = f.read()
    
    print(json.dumps({
        "status": "success",
        "style_name": style_name,
        "content": content
    }))

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print(json.dumps({
            "status": "error",
            "message": "Usage: manage_styles.py [list|active|set|create|update|read] [args]"
        }))
        sys.exit(1)
    
    command = sys.argv[1]
    
    if command == "list":
        list_styles()
    elif command == "active":
        active = get_active_style()
        print(json.dumps({
            "status": "success",
            "active_style": active
        }))
    elif command == "set" and len(sys.argv) >= 3:
        set_active_style(sys.argv[2])
    elif command == "create" and len(sys.argv) >= 4:
        create_style(sys.argv[2], sys.argv[3])
    elif command == "update" and len(sys.argv) >= 4:
        update_style(sys.argv[2], sys.argv[3])
    elif command == "read" and len(sys.argv) >= 3:
        read_style(sys.argv[2])
    else:
        print(json.dumps({
            "status": "error",
            "message": f"Invalid command or missing arguments: {command}"
        }))
        sys.exit(1)
