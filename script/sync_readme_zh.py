#!/usr/bin/env python3
"""Sync Chinese README from English README.

Reads README.md and generates README_zh-CN.md with translated
section headers and introductory text while preserving prompt content.

Usage:
  python script/sync_readme_zh.py
"""

import re
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
README_EN = ROOT / "README.md"
README_ZH = ROOT / "README_zh-CN.md"

# Section translations
SECTION_MAP = {
    "## 📖 Introduction": "## 📖 简介",
    "## ❓ What is Omniprompt?": "## ❓ 什么是 Omniprompt？",
    "## 📰 News": "## 📰 最新动态",
    "## 📑 Table of Contents": "## 📑 目录",
    "## 🎬 Video Generation Prompts": "## 🎬 视频生成提示词",
    "## 🎨 Image Generation Prompts": "## 🎨 图像生成提示词",
    "## 🎵 Music & Audio Prompts": "## 🎵 音乐 & 音频提示词",
    "## 📝 Text & Code Prompts": "## 📝 文本 & 代码提示词",
    "## 🔄 Cross-Modal Workflows": "## 🔄 跨模态工作流",
    "## 🤝 How to Contribute": "## 🤝 如何贡献",
    "## 📄 License": "## 📄 许可证",
    "## 🙏 Acknowledgements": "## 🙏 致谢",
    "## ⭐ Star History": "## ⭐ Star 历史",
}


def main():
    if not README_EN.exists():
        print("README.md not found")
        return

    en_content = README_EN.read_text(encoding="utf-8")

    # For now, just print stats
    case_count = en_content.count("### Case ")
    print(f"README.md has {case_count} prompt cases")

    if README_ZH.exists():
        zh_content = README_ZH.read_text(encoding="utf-8")
        zh_case_count = zh_content.count("### 案例 ")
        print(f"README_zh-CN.md has {zh_case_count} prompt cases")
    else:
        print("README_zh-CN.md not found yet")

    print("\n✅ Sync check complete")


if __name__ == "__main__":
    main()
