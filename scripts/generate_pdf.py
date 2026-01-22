#!/usr/bin/env python3
"""
Generate PDF from LinkedIn content.
"""
import os
import sys
import json
from pathlib import Path
from datetime import datetime

try:
    from reportlab.lib.pagesizes import letter
    from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
    from reportlab.lib.units import inch
    from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
    from reportlab.lib.enums import TA_LEFT
except ImportError:
    print(json.dumps({
        "status": "error",
        "message": "reportlab library not installed. Install with: pip install reportlab --break-system-packages"
    }))
    sys.exit(1)

def create_pdf(content, output_dir, filename=None):
    """Create a PDF from markdown-like content."""
    # Ensure output directory exists
    output_path = Path(output_dir)
    output_path.mkdir(parents=True, exist_ok=True)
    
    # Generate filename if not provided
    if not filename:
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        filename = f"linkedin_content_{timestamp}.pdf"
    
    # Ensure .pdf extension
    if not filename.endswith('.pdf'):
        filename += '.pdf'
    
    full_path = output_path / filename
    
    # Create PDF
    doc = SimpleDocTemplate(
        str(full_path),
        pagesize=letter,
        rightMargin=72,
        leftMargin=72,
        topMargin=72,
        bottomMargin=72
    )
    
    # Container for the 'Flowable' objects
    elements = []
    
    # Define styles
    styles = getSampleStyleSheet()
    
    # Custom style for LinkedIn content
    linkedin_style = ParagraphStyle(
        'LinkedInContent',
        parent=styles['Normal'],
        fontSize=11,
        leading=16,
        alignment=TA_LEFT,
        spaceAfter=12,
        fontName='Helvetica'
    )
    
    title_style = ParagraphStyle(
        'LinkedInTitle',
        parent=styles['Heading1'],
        fontSize=16,
        leading=20,
        spaceAfter=20,
        textColor='#0077B5',  # LinkedIn blue
        fontName='Helvetica-Bold'
    )
    
    # Process content - split into paragraphs
    paragraphs = content.split('\n\n')
    
    # Add title if first paragraph looks like a title
    if paragraphs and len(paragraphs[0]) < 100:
        elements.append(Paragraph(paragraphs[0], title_style))
        paragraphs = paragraphs[1:]
    
    # Add content paragraphs
    for para in paragraphs:
        if para.strip():
            # Replace markdown-like formatting with HTML
            para = para.replace('**', '<b>').replace('**', '</b>')
            para = para.replace('*', '<i>').replace('*', '</i>')
            para = para.replace('\n', '<br/>')
            
            elements.append(Paragraph(para, linkedin_style))
            elements.append(Spacer(1, 0.1*inch))
    
    # Build PDF
    doc.build(elements)
    
    print(json.dumps({
        "status": "success",
        "message": f"PDF created successfully",
        "filepath": str(full_path),
        "filename": filename
    }))

if __name__ == "__main__":
    if len(sys.argv) < 3:
        print(json.dumps({
            "status": "error",
            "message": "Usage: generate_pdf.py <content> <output_directory> [filename]"
        }))
        sys.exit(1)
    
    content = sys.argv[1]
    output_dir = sys.argv[2]
    filename = sys.argv[3] if len(sys.argv) >= 4 else None
    
    create_pdf(content, output_dir, filename)
