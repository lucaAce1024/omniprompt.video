# Contributing to Awesome Omniprompt

Please submit high-quality AI prompts with proven results.

## Guidelines

- Only include prompts that produce excellent, reproducible results
- Include the AI model name (e.g., Seedance 2.0, GPT-Image-2, Midjourney v6, Suno v4)
- Credit the original author if the prompt is not your own creation
- Keep entries curated and non-duplicate
- Update English README first when changing structure
- Keep links, section names, and numbering consistent
- For image/video outputs, include the actual output file in `images/` directory

## File Naming Convention

- Images: `images/{category}_case{N}/output.jpg`
- Categories: `video`, `image`, `music`, `text`, `workflow`

## Prompt Format

Each prompt entry should include:

```
### Case N: [Descriptive Title]

**Prompt:**

\`\`\`
[The actual prompt text]
\`\`\`

| Output |
| :---: |
| [Image or link to video] |

**Model:** [AI Model] | **Category:** [Category] | **[🔗 Try on Omniprompt.video →](https://omniprompt.video)**
```
