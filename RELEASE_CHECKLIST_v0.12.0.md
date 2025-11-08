# HZ_Dwell v0.12.0 Release Checklist

## 📋 发布前检查清单

### ✅ 构建验证
- [x] 成功构建可执行文件 (HZ_Dwell.exe)
- [x] 文件大小合理 (37.3 MB)
- [x] 包含应用程序图标
- [x] 生成BUILD_INFO.md文档

### ✅ 功能验证
- [ ] 测试双语界面切换功能
- [ ] 验证复制粘贴按钮功能
- [ ] 测试悬停点击各种模式
- [ ] 确认设置保存和加载
- [ ] 验证深色主题显示

### ✅ 发布材料准备
- [x] RELEASE_NOTES_v0.12.0.md - 详细发布说明
- [x] BUILD_INFO.md - 构建信息
- [x] README.md - 已更新到v0.12.0
- [x] 可执行文件 dist/HZ_Dwell.exe

## 📦 发布内容

### 主要文件
```
HZ_Dwell_v0.12.0_Windows.exe  (重命名自 HZ_Dwell.exe)
├── 单文件可执行程序
├── 大小: 37.3 MB  
├── 支持: Windows 10/11
└── 包含: 所有依赖库 + 图标
```

### 支持文档
```
RELEASE_NOTES_v0.12.0.md      - 发布说明
BUILD_INFO.md                 - 构建信息  
README.md                     - 项目说明
```

## 🚀 GitHub Release 创建步骤

### 1. 准备发布文件
```bash
# 重命名可执行文件添加版本号
copy dist\HZ_Dwell.exe HZ_Dwell_v0.12.0_Windows.exe

# 创建SHA256校验文件
certutil -hashfile HZ_Dwell_v0.12.0_Windows.exe SHA256 > HZ_Dwell_v0.12.0_Windows.exe.sha256
```

### 2. Git 标签和提交
```bash
# 创建版本标签
git tag -a v0.12.0 -m "Release v0.12.0 - 双语支持与剪贴板功能"

# 推送标签
git push origin v0.12.0
```

### 3. GitHub Release 配置
- **标签版本**: v0.12.0
- **发布标题**: HZ_Dwell v0.12.0 - 双语支持与增强剪贴板功能
- **描述**: 使用 RELEASE_NOTES_v0.12.0.md 的内容
- **附件**: 
  - HZ_Dwell_v0.12.0_Windows.exe
  - HZ_Dwell_v0.12.0_Windows.exe.sha256
  - Source code (zip)
  - Source code (tar.gz)

### 4. 发布设置
- [x] 设为最新发布版本
- [x] 发布到主分支 (main/master)
- [ ] 预发布 (如果是Beta版本)

## 📊 发布后检查

### 验证清单
- [ ] 下载链接可以正常访问
- [ ] SHA256校验值正确
- [ ] 发布说明格式正确
- [ ] 标签正确关联到对应提交

### 推广渠道
- [ ] 更新项目README的下载链接
- [ ] 在Issues中通知等待新功能的用户
- [ ] 社区分享 (如果适用)

## 📝 下一步计划

### 即将推出的功能
- [ ] 更多语言支持 (English、日本語等)
- [ ] macOS 和 Linux 版本发布
- [ ] 自动更新检查功能
- [ ] 插件系统架构

### 长期规划
- [ ] 云端配置同步
- [ ] 手势识别功能
- [ ] 语音控制集成
- [ ] 无障碍功能扩展

---

## 💡 发布提示

1. **文件命名**: 使用语义化版本号和平台标识
2. **校验文件**: 提供SHA256确保文件完整性  
3. **向后兼容**: 确保设置文件向后兼容
4. **测试覆盖**: 在不同Windows版本上测试

---

**构建时间**: 2025年11月8日  
**构建环境**: Windows 10, Python 3.12.8  
**发布状态**: 准备就绪 ✅
