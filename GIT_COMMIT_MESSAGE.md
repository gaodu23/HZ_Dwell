# Git 提交信息

## 提交摘要
```
feat: release v0.12.0 with bilingual support and enhanced clipboard functions
```

## 提交描述
```
- Add complete Chinese/English bilingual interface support
- Implement copy and paste buttons with visual feedback
- Introduce smart language switching system in settings
- Redesign with unified dark theme and improved layouts
- Refactor translation system architecture for modularity
- Enhance error handling and user experience
- Optimize memory usage and performance
- Fix multiple interface display issues
- Improve cross-platform compatibility

BREAKING CHANGE: Settings structure updated for language support, automatic migration included
```

---

## 发布命令

### 1. 提交更改
```bash
git add .
git commit -m "feat: release v0.12.0 with bilingual support and enhanced clipboard functions

- Add complete Chinese/English bilingual interface support
- Implement copy and paste buttons with visual feedback  
- Introduce smart language switching system in settings
- Redesign with unified dark theme and improved layouts
- Refactor translation system architecture for modularity
- Enhance error handling and user experience
- Optimize memory usage and performance
- Fix multiple interface display issues
- Improve cross-platform compatibility

BREAKING CHANGE: Settings structure updated for language support, automatic migration included"
```

### 2. 创建标签
```bash
git tag -a v0.12.0 -m "Release v0.12.0 - 双语支持与剪贴板功能

主要功能:
- 完整的中英文双语界面支持
- 增强的复制粘贴功能
- 现代化深色主题设计
- 智能语言切换系统
- 优化的用户体验"
```

### 3. 推送到远程
```bash
git push origin main
git push origin v0.12.0
```

---

这个提交信息遵循了Conventional Commits规范，Release Please将能够：
1. 识别这是一个新功能发布 (feat:)
2. 检测到破坏性更改 (BREAKING CHANGE)
3. 自动生成发布说明
4. 更新版本号
