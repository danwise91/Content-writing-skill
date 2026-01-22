# Content Writing Skill for Claude Code

A comprehensive content creation skill for Claude Code that helps you write professional, engaging content across multiple platforms with customizable writing styles.

## Features

- 🎯 **Multi-Platform Support** - Write for LinkedIn, Twitter, blogs, newsletters, and more
- ✍️ **Customizable Writing Styles** - Create and manage multiple style profiles
- 📝 **Style Learning** - Build custom styles from your own writing samples or screenshots
- 🔄 **Easy Style Switching** - Switch between styles instantly
- 📄 **PDF Export** - Save your content as PDFs for reference or approval workflows
- 📚 **Pre-loaded Examples** - Includes reference examples across multiple platforms

## Installation

1. Download the `content-writing.skill` file from the [releases page](https://github.com/yourusername/content-writing-skill/releases)
2. In Claude Code, run:
   ```bash
   skill install content-writing.skill
   ```
3. Start creating content!

## Quick Start

Simply say to Claude:
- "I need to write a LinkedIn post"
- "Help me create a Twitter thread"
- "Write a blog post about..."
- "Create a newsletter section"

Claude will guide you through the entire process:
1. Select or confirm your writing style
2. Choose your platform (LinkedIn, Twitter, blog, etc.)
3. Provide your topic and word count
4. Add any supporting materials (optional)
5. Get your content exported as a PDF

## Usage Examples

### Create a LinkedIn Post
```
You: "Write a LinkedIn post about product management lessons"
Claude: [Guides you through the process]
```

### Create a Twitter Thread
```
You: "Create a Twitter thread about AI trends"
Claude: [Asks for details, generates thread, exports PDF]
```

### Create Custom Style
```
You: "I want to create a new writing style for my blog"
Claude: [Requests writing samples, creates style guide]
```

## Platform Support

- **LinkedIn** - Professional posts, thought leadership, company updates
- **Twitter** - Threads, educational content, hot takes
- **Blog Posts** - How-to guides, case studies, opinion pieces
- **Newsletters** - Weekly updates, curated content, personal insights
- **General** - Any professional written content

## File Structure

```
content-writing/
├── references/           # Platform examples and templates
├── scripts/              # Python automation scripts
├── styles/              # Writing style guides
├── SKILL.md            # Main skill instructions
├── README.md           # This file
├── LICENSE             # MIT License
└── requirements.txt    # Python dependencies
```

## Writing Styles

The skill comes with a pre-loaded professional style that works across platforms. You can:

- **Create new styles** from your own writing samples
- **Switch between styles** for different purposes
- **Update styles** as your voice evolves
- **Maintain multiple styles** for different platforms or brands

### Example Style Types
- `linkedin_thought_leadership` - Industry insights and expertise
- `twitter_educational` - Teaching threads and tips
- `blog_how_to` - Tutorial and guide content
- `newsletter_personal` - Weekly updates and reflections

## Requirements

- Claude Code
- Python 3.7+
- reportlab (for PDF generation)

## Contributing

Contributions are welcome! Please feel free to submit a Pull Request.

1. Fork the repository
2. Create your feature branch (`git checkout -b feature/AmazingFeature`)
3. Commit your changes (`git commit -m 'Add some AmazingFeature'`)
4. Push to the branch (`git push origin feature/AmazingFeature`)
5. Open a Pull Request

## License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

## Support

If you encounter any issues or have suggestions:
- Open an issue on GitHub
- Check the [User Guide](Content_Writing_User_Guide.md) for detailed documentation

## Roadmap

- [ ] Add support for more platforms (Instagram, Medium, etc.)
- [ ] Template library expansion
- [ ] Analytics integration for style performance
- [ ] Collaborative style sharing

## Acknowledgments

Built for Claude Code to help content creators write better, faster, and more consistently across platforms.

---

**Ready to get started?** Install the skill and say: "Help me write content for [platform]"
