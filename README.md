# APIYI Coze 综合插件 🚀

> **🏆 精品档提交作品** — 支持 20+ 图像模型 + 3 个视频模型，文生图、图生图、视频生成全覆盖

Coze 标准结构插件，调用 [APIYI](https://api.apiyi.com) 平台的一站式 AI 生成能力。

---

## ✨ 功能特性

| 功能 | 状态 |
|------|------|
| ✅ **文生图** — 输入文字描述，生成高质量图片 | ✅ |
| ✅ **图生图** — 上传原图 + 描述，智能编辑 | ✅ |
| ✅ **视频生成** — 文字描述生成短视频（Sora 2 / VEO 3.1） | ✅ |
| ✅ **20+ 模型支持** — Nano Banana、GPT-Image、Flux、Sora 等 | ✅ |
| ✅ **多尺寸** — 正方形、16:9、9:16 等 7 种尺寸 | ✅ |
| ✅ **批量生成** — 一次生成 1-4 张图片 | ✅ |
| ✅ **8 个工作流模板** — 电商/封面/头像/插画/编辑/壁纸/短视频/宣传片 | ✅ |

---

## 🚀 快速开始

### 1. 注册 APIYI

访问 [APIYI 平台](https://api.apiyi.com) 注册账号，获取 API Key。

新用户赠送 **$0.05 测试额度**，首次充值额外赠送 $1。

### 2. 在 Coze 中安装

#### 方式 A：手动上传插件包（推荐）

1. 下载本仓库的 ZIP
2. 在 Coze 中：技能 → 添加技能 → 自定义技能
3. 上传 ZIP 包（包含 `SKILL.md` + `scripts/apiyi_bridge.py`）
4. 配置凭证 `apiyi_key`：填入你的 APIYI API Key

#### 方式 B：克隆仓库

```bash
git clone https://github.com/YOUR_USERNAME/apiyi-coze-plugin.git
cd apiyi-coze-plugin
# 打包为 ZIP
zip -r apiyi-coze-plugin.zip SKILL.md scripts/ 模型支持列表.md 工作流示例模板.md
# 然后在 Coze 中上传
```

### 3. 使用示例

#### 文生图
```
生成一只可爱的橘猫，1024x1024，用 Nano Banana 模型
```

#### 图生图
```
把这张照片转成赛博朋克风格 [上传图片]
```

#### 视频生成
```
城市夜景，霓虹灯闪烁，赛博朋克风格，5 秒视频
```

---

## 📁 项目结构

```
apiyi-coze-plugin/
├── SKILL.md                    # Coze 技能描述（核心）
├── scripts/
│   └── apiyi_bridge.py         # 主逻辑：图像 + 视频生成
├── screenshots/                # 模型实测截图（待补充）
├── 工作流示例模板.md           # 8 个场景模板
├── 模型支持列表.md             # 20+ 模型完整列表
├── test_api.py                 # 离线测试脚本
├── README.md                   # 本文档
└── LICENSE                     # MIT
```

---

## 🧪 本地测试

```bash
# 安装依赖
pip install requests

# 测试单个模型
python test_api.py --key YOUR_API_KEY --model gemini-2.5-flash-image-preview

# 测试全部模型
python test_api.py --key YOUR_API_KEY --all

# 测试视频生成
python test_api.py --key YOUR_API_KEY --mode text2video --model sora-2
```

---

## 🏆 Bounty 提交

**提交类别**：精品档（¥1000-3000 + ¥2000-5000 额度）

**提交材料清单**：
- [ ] GitHub 公开仓库（MIT 协议）
- [ ] SKILL.md + Python 脚本
- [ ] 20+ 模型支持（含视频模型）
- [ ] 文生图 + 图生图 + 视频生成
- [ ] 8 个工作流模板
- [ ] 模型实测截图
- [ ] Coze 官方校验通过

**提交方式**：
1. 加 APIYI 客服微信备注「插件悬赏」
2. 或通过官网底部「开发者计划」提交

---

## 📝 更新日志

### v1.0 (2026-05)
- 🎉 首次发布
- ✅ 支持 20 个图像模型 + 3 个视频模型
- ✅ 文生图、图生图、视频生成三大模式
- ✅ 8 个工作流模板
- ✅ 完整的测试脚本

---

**MIT License** © 2026 APIYI Plugin Contributors
