# HZ_Dwell 鼠标悬停点击工具

<div align="center">

![HZ_Dwell Logo](dwellpy/assets/icons/Dwellpy.png)

**一个功能强大的鼠标悬停点击辅助工具，支持中英文双语界面**

[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.12+](https://img.shields.io/badge/python-3.12+-blue.svg)](https://www.python.org/downloads/)
[![PyQt6](https://img.shields.io/badge/PyQt6-6.4+-green.svg)](https://pypi.org/project/PyQt6/)

[中文](#中文文档) | [English](#english-documentation)

</div>

---

## 中文文档

### 🌟 主要特性

#### 🌍 **双语支持 (新增功能)**
- **完整的中英文界面翻译**：所有界面元素支持中文简体和英文切换
- **智能语言切换**：在设置 → 常规 → 界面语言中选择语言，重启后生效
- **本地化用户体验**：包括按钮、菜单、对话框和设置界面的完整翻译

#### ⌨️ **增强的剪贴板功能 (新增功能)**
- **复制按钮**：快速复制选中的文本或内容
- **粘贴按钮**：一键粘贴剪贴板内容
- **视觉反馈**：复制/粘贴操作带有成功/失败的视觉提示

#### 🖱️ **核心悬停点击功能**
- **自动点击**：鼠标悬停指定时间后自动触发点击
- **多种点击模式**：左键、右键、双击、拖拽操作
- **可调节参数**：悬停时间、移动检测阈值等精细设置

#### 🎨 **现代化界面**
- **深色主题**：统一的深色界面设计，护眼舒适
- **浮动工具栏**：紧凑的工具栏设计，不占用过多屏幕空间
- **视觉点击反馈**：点击位置的彩色指示器

#### 🔧 **高级功能**
- **滚动小部件**：智能滚动辅助工具
- **圆形菜单**：快捷操作菜单
- **透明度控制**：可调节界面透明度
- **开机启动**：支持系统启动时自动运行

### 📋 系统要求

- **操作系统**: Windows 10/11, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.12 或更高版本 (仅源码运行)
- **内存**: 最少 100MB 可用内存
- **磁盘空间**: 50MB 可用空间

### 🚀 快速开始

#### 方法一：下载可执行文件 (推荐)
1. 从 [Releases](../../releases) 下载最新版本 `HZ_Dwell_v0.12.0_Windows.exe`
2. 双击运行即可开始使用 (无需安装)
3. 首次运行会显示中文界面，可在设置中切换为英文

#### 方法二：从源码运行
```bash
# 克隆项目
git clone https://github.com/your-username/HZ_Dwell.git
cd HZ_Dwell

# 安装依赖
pip install -r dwellpy/requirements.txt

# 运行程序
python launcher.py
```

### 🎮 使用指南

#### 基本操作
1. **启动程序**：运行后会显示浮动工具栏
2. **开启/关闭**：点击 "开关" 按钮启用或禁用悬停点击
3. **选择操作模式**：
   - 🖱️ **左键**：普通左键点击
   - 🖱️ **右键**：右键菜单点击  
   - ⚡ **双击**：双击操作
   - 📋 **复制**：复制选中内容 *(新功能)*
   - 📋 **粘贴**：粘贴剪贴板内容 *(新功能)*
   - 🖱️ **拖拽**：拖拽移动操作
   - 📜 **滚动**：显示滚动辅助工具
   - 🎯 **菜单**：打开圆形操作菜单

#### 语言切换 *(新功能)*
1. 点击 "设置" 按钮 (⚙️)
2. 选择 "常规" 标签页
3. 在 "界面语言" 下拉菜单中选择：
   - **中文简体** (默认)
   - **English**
4. 点击确定，然后选择 "立即重启" 使更改生效

#### 个性化设置
- **悬停时间**：调整鼠标静止多久后触发点击 (0.5-3.0秒)
- **移动阈值**：设置鼠标移动检测的像素范围
- **界面透明度**：调节工具栏的透明程度
- **点击颜色**：自定义不同操作的指示器颜色
- **启动行为**：设置开机自启动和默认激活状态

### 🛠️ 编译说明

如需自行编译可执行文件：

```bash
# 安装构建工具
pip install pyinstaller psutil

# 执行构建脚本
python utils/build_executable.py
```

编译完成后，可执行文件位于 `dist/HZ_Dwell.exe`

### 📦 最新发布版本

**当前版本**: v0.12.0  
**发布日期**: 2025年11月8日  
**文件大小**: 37.3 MB (Windows单文件版)  
**构建环境**: Windows 10, Python 3.12.8  

**下载地址**: [GitHub Releases](../../releases/latest)

### 🌐 支持的语言

| 语言 | 状态 | 代码 |
|------|------|------|
| 中文简体 | ✅ 完整支持 | zh_CN |
| English | ✅ 完整支持 | en_US |

*更多语言支持计划中...*

### 📝 更新日志

#### v0.12.0 (2025年11月) - 重大功能更新
- 🌍 **新增**: 完整的中英文双语界面支持
  - 所有界面元素支持中文简体/英文切换
  - 智能语言切换系统，重启后生效
  - 80+ 界面文本完整本地化翻译
- 📋 **新增**: 增强的剪贴板功能
  - 复制按钮：快速复制选中内容
  - 粘贴按钮：一键粘贴剪贴板内容  
  - 可视化操作反馈系统
- 🎨 **改进**: 现代化界面设计
  - 统一的深色主题配色方案
  - 优化的对话框布局和文本对齐
  - 增强的视觉反馈效果
- 🔧 **改进**: 重构核心系统
  - 模块化的翻译系统架构
  - 改进的设置持久化机制
  - 优化的错误处理和用户体验
- 🐛 **修复**: 稳定性和兼容性
  - 修复多项界面显示问题
  - 改进跨平台兼容性
  - 优化内存使用和性能

### 🤝 贡献

欢迎提交 Issue 和 Pull Request！

### 📄 许可证

本项目采用 MIT 许可证 - 查看 [LICENSE](LICENSE) 文件了解详情。

### 🏢 开发商

**河北弘兆航空科技有限公司**  
Hebei Hongzhao Aviation Technology Co., Ltd.

---

## English Documentation

### 🌟 Key Features

#### 🌍 **Bilingual Support (New Feature)**
- **Complete Chinese/English Interface Translation**: All UI elements support switching between Simplified Chinese and English
- **Smart Language Switching**: Select language in Settings → General → Interface Language, takes effect after restart
- **Localized User Experience**: Complete translation of buttons, menus, dialogs, and settings interface

#### ⌨️ **Enhanced Clipboard Functions (New Feature)**
- **Copy Button**: Quickly copy selected text or content
- **Paste Button**: One-click paste from clipboard
- **Visual Feedback**: Copy/paste operations with success/failure visual indicators

#### 🖱️ **Core Dwell Click Functionality**
- **Auto Click**: Automatically trigger clicks after hovering for specified time
- **Multiple Click Modes**: Left click, right click, double click, drag operations
- **Adjustable Parameters**: Fine-tuned dwell time, movement detection threshold settings

#### 🎨 **Modern Interface**
- **Dark Theme**: Unified dark interface design for comfortable viewing
- **Floating Toolbar**: Compact toolbar design that doesn't occupy excessive screen space
- **Visual Click Feedback**: Colorful indicators showing click positions

#### 🔧 **Advanced Features**
- **Scroll Widget**: Intelligent scrolling assistance tool
- **Circular Menu**: Quick action menu
- **Transparency Control**: Adjustable interface transparency
- **Startup Launch**: Support for automatic startup with system

### 📋 System Requirements

- **Operating System**: Windows 10/11, macOS 10.14+, Linux (Ubuntu 18.04+)
- **Python**: 3.12 or higher (source code only)
- **Memory**: Minimum 100MB available memory
- **Disk Space**: 50MB available space

### 🚀 Quick Start

#### Method 1: Download Executable (Recommended)
1. Download the latest `HZ_Dwell_v0.12.0_Windows.exe` from [Releases](../../releases)
2. Double-click to run (no installation required)
3. First run displays Chinese interface, switch to English in settings

#### Method 2: Run from Source
```bash
# Clone the project
git clone https://github.com/your-username/HZ_Dwell.git
cd HZ_Dwell

# Install dependencies
pip install -r dwellpy/requirements.txt

# Run the program
python launcher.py
```

### 🎮 User Guide

#### Basic Operations
1. **Start Program**: A floating toolbar appears after running
2. **On/Off**: Click the "On/Off" button to enable or disable dwell clicking
3. **Select Operation Mode**:
   - 🖱️ **Left**: Normal left click
   - 🖱️ **Right**: Right-click menu
   - ⚡ **Double**: Double-click operation
   - 📋 **Copy**: Copy selected content *(New Feature)*
   - 📋 **Paste**: Paste clipboard content *(New Feature)*
   - 🖱️ **Drag**: Drag and drop operations
   - 📜 **Scroll**: Show scroll assistance tool
   - 🎯 **Menu**: Open circular action menu

#### Language Switching *(New Feature)*
1. Click the "Setup" button (⚙️)
2. Select the "General" tab
3. In the "Interface Language" dropdown, choose:
   - **中文简体** (Default)
   - **English**
4. Click OK, then select "Restart Now" for changes to take effect

#### Personalization Settings
- **Dwell Time**: Adjust how long the mouse stays still before triggering click (0.5-3.0 seconds)
- **Movement Threshold**: Set pixel range for mouse movement detection
- **Interface Transparency**: Adjust toolbar transparency level
- **Click Colors**: Customize indicator colors for different operations
- **Startup Behavior**: Configure auto-startup and default activation state

### 🛠️ Build Instructions

To compile the executable yourself:

```bash
# Install build tools
pip install pyinstaller psutil

# Execute build script
python utils/build_executable.py
```

After compilation, the executable is located at `dist/HZ_Dwell.exe`

### 📦 Latest Release

**Current Version**: v0.12.0  
**Release Date**: November 8, 2025  
**File Size**: 37.3 MB (Windows single-file)  
**Build Environment**: Windows 10, Python 3.12.8  

**Download**: [GitHub Releases](../../releases/latest)

### 🌐 Supported Languages

| Language | Status | Code |
|----------|--------|------|
| 中文简体 | ✅ Full Support | zh_CN |
| English | ✅ Full Support | en_US |

*More language support planned...*

### 📝 Changelog

#### v0.12.0 (November 2025) - Major Feature Update
- 🌍 **New**: Complete Chinese/English bilingual interface support
  - All UI elements support switching between Simplified Chinese and English
  - Smart language switching system, takes effect after restart
  - 80+ interface texts with complete localization
- 📋 **New**: Enhanced clipboard functions
  - Copy button: Quickly copy selected content
  - Paste button: One-click paste clipboard content
  - Visual operation feedback system
- 🎨 **Improved**: Modern interface design
  - Unified dark theme color scheme
  - Optimized dialog layouts and text alignment
  - Enhanced visual feedback effects
- 🔧 **Improved**: Refactored core systems
  - Modular translation system architecture
  - Improved settings persistence mechanism
  - Optimized error handling and user experience
- 🐛 **Fixed**: Stability and compatibility
  - Fixed multiple interface display issues
  - Improved cross-platform compatibility
  - Optimized memory usage and performance

### 🤝 Contributing

Issues and Pull Requests are welcome!

### 📄 License

This project is licensed under the MIT License - see the [LICENSE](LICENSE) file for details.

### 🏢 Developer

**Hebei Hongzhao Aviation Technology Co., Ltd.**  
河北弘兆航空科技有限公司

---

<div align="center">

**如有问题或建议，欢迎联系我们！**  
**For questions or suggestions, feel free to contact us!**

</div>
