---
name: content-writing
description: Professional content creation skill with customizable writing styles for multiple platforms (LinkedIn, Twitter, blogs, newsletters, etc.). Use when Claude needs to write, draft, or create social media posts, articles, or any written content for the user. This skill maintains multiple writing style guides, allows style customization through writing samples, and exports content as PDF. Triggers include requests to write content for any platform, create posts, draft professional content, or manage writing styles.
---

# Content Writing

This skill helps create professional, engaging content for multiple platforms while maintaining consistent writing styles. It supports multiple style profiles, style customization, and PDF export.

## Workflow Overview

The content writing process follows this sequence:

1. **Style Management** - Select or create writing style profiles
2. **Content Planning** - Gather topic details and requirements  
3. **Content Creation** - Generate content following the active style
4. **Export** - Save content as PDF in the "Content" folder

## Main Menu

When the user requests content creation, present this menu:

```
Content Writing Menu:

1. Write new content (using active style)
2. Manage styles
   - View available styles
   - Switch active style
   - Create new style
   - Update existing style
3. View active style guide

What would you like to do?
```

## Style Management

### Viewing Available Styles

Run the manage_styles.py script to list all styles:

```bash
python scripts/manage_styles.py list
```

Display the results in a user-friendly format showing each style's name and preview.

### Viewing Active Style

To check which style is currently active:

```bash
python scripts/manage_styles.py active
```

To read the active style guide:

```bash
python scripts/manage_styles.py read <style_name>
```

### Switching Styles

When the user wants to switch to a different style:

1. Show available styles
2. Ask which style to activate
3. Run: `python scripts/manage_styles.py set <style_name>`

### Creating New Styles

When creating a new style from writing samples:

1. Ask for a name for this style (will be sanitized to filename-safe format)
2. Request writing samples:
   - Text samples (paste directly)
   - Screenshots of posts (analyze with vision)
   - Links to posts (if provided)
   - Or combination of the above
3. Analyze the samples for:
   - Tone and voice characteristics
   - Sentence structure patterns
   - Vocabulary choices
   - Formatting preferences
   - Hook styles
   - Engagement tactics
   - Common patterns or templates
4. Create comprehensive style guide documenting these patterns
5. Save using: `python scripts/manage_styles.py create "<style_name>" "<style_content>"`

**Style Guide Template:**

Use this structure for new style guides (adapt based on samples):

```markdown
# [Style Name]

## Overview
[Brief description of this writing style]

## Tone & Voice
- [Key tone characteristic]
- [Voice characteristic]
- [Personality trait]

## Structure Guidelines
[Typical post structure patterns]

## Formatting Preferences
[How this style uses formatting]

## Language Patterns
[Vocabulary, sentence structure, common phrases]

## Hook Styles
[Types of openings this style uses]

## Engagement Tactics
[How this style drives interaction]

## Examples
[2-3 representative examples if helpful]
```

### Updating Styles

When updating an existing style:

1. Confirm which style to update
2. Read current style: `python scripts/manage_styles.py read <style_name>`
3. Request new writing samples or specific changes
4. Analyze updates and modify style guide accordingly
5. Save changes: `python scripts/manage_styles.py update "<style_name>" "<updated_content>"`

Note: Original file is backed up automatically as `<style_name>.md.backup`

## Content Creation Workflow

### Step 1: Gather Requirements

Ask the user for:

1. **Platform/Purpose**: What platform is this for? (LinkedIn, Twitter, blog, newsletter, etc.)
2. **Topic/Content Direction**: What should the content be about? What key points to cover?
3. **Word Count Range**: Minimum and maximum word count (e.g., "150-200 words")
4. **Supporting Materials** (optional):
   - Links to reference articles
   - Research or data to include
   - Specific facts to incorporate

**Example questions:**
- "What platform is this content for? (LinkedIn, Twitter, blog, etc.)"
- "What's the main topic or message?"
- "What word count range would you like?"
- "Do you have any links, articles, or supporting research to include?"

### Step 2: Load Active Style

Before writing, always load the active style guide:

```bash
python scripts/manage_styles.py active
python scripts/manage_styles.py read <active_style_name>
```

If helpful, also review `references/examples.md` for structural inspiration.

### Step 3: Create Content

Write the content following these principles:

1. **Match the active style guide** - Follow tone, structure, and formatting preferences
2. **Honor word count** - Stay within the specified range
3. **Incorporate research** - Weave in any provided links or facts naturally
4. **Optimize for the target platform**:
   - **LinkedIn**: Strong hook in first 1-2 lines, mobile-friendly formatting, clear value proposition, engagement-driving close
   - **Twitter**: Concise, punchy, hook-first, thread-aware formatting
   - **Blog**: Compelling headline, scannable headers, SEO-friendly structure
   - **Newsletter**: Personal tone, clear sections, actionable takeaways
   - **Other platforms**: Adapt based on platform conventions

5. **Structure** (adapt to platform):
   - Hook (attention-grabbing opening)
   - Body (core message with specifics)
   - Takeaway/CTA (clear next step or question)
   - Platform-specific elements (hashtags, thread numbers, etc.)

### Step 4: Export to PDF

After creating the content:

1. Generate a descriptive filename (e.g., "linkedin_post_product_tips.pdf" or "twitter_thread_ai_insights.pdf")
2. Create the PDF: `python scripts/generate_pdf.py "<content>" "Content" "<filename>"`
3. Present the completed PDF to the user

The PDF will be saved in the "Content" directory within the skill folder.

## Best Practices

### Content Quality Checklist

Before exporting, verify:
- ✓ Hook/opening is compelling for the target platform
- ✓ Content is formatted appropriately for the platform (mobile-friendly, thread format, etc.)
- ✓ Content matches active style guide
- ✓ Word count is within specified range
- ✓ Value is clear to the reader
- ✓ CTA or question drives engagement (where appropriate)
- ✓ Platform-specific elements included (hashtags, thread numbers, SEO keywords, etc.)

### Style Guide Maintenance

- Create separate styles for different platforms or purposes (LinkedIn thought leadership, Twitter threads, blog posts, newsletters, etc.)
- Update styles periodically based on performance
- Keep style guides concise but comprehensive
- Include examples when patterns are complex

### File Organization

```
content-writing/
├── styles/
│   ├── default.md (pre-loaded LinkedIn style)
│   ├── twitter_thread.md (user-created)
│   ├── blog_post.md (user-created)
│   └── [custom styles...]
├── Content/
│   ├── linkedin_post_topic1.pdf
│   ├── twitter_thread_topic2.pdf
│   ├── blog_post_topic3.pdf
│   └── [exported PDFs...]
└── active_style.txt (tracks current style)
```

## Common Scenarios

### Scenario 1: First-time user

1. Show main menu
2. User likely selects "Write new content"
3. Explain default style is active (or let them browse styles first)
4. Proceed with content creation workflow

### Scenario 2: User wants their own style

1. Select "Manage styles" → "Create new style"
2. Request writing samples
3. Analyze and create comprehensive style guide
4. Set as active style
5. Proceed with content creation

### Scenario 3: Batch content creation

1. Confirm active style is correct (or create platform-specific style)
2. For each piece:
   - Gather requirements (including platform)
   - Create content
   - Export to PDF
3. All PDFs saved to same "Content" folder

## Technical Notes

- Style files are stored as markdown in `styles/` directory
- Active style tracked in `active_style.txt`
- PDFs generated using reportlab library
- All scripts output JSON for easy parsing
- Backup files created when updating styles

## Dependencies

Required Python packages:
- reportlab (for PDF generation)

Install if missing:
```bash
pip install reportlab --break-system-packages
```
