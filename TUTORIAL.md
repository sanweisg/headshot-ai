# 🚀 HeadshotAI — 保姆级教程

> 从零开始，搭建一个AI专业头像生成器网站，面向全球用户赚钱。

---

## 📋 目录

1. [项目是什么](#项目是什么)
2. [你需要准备什么](#你需要准备什么)
3. [第一步：安装工具](#第一步安装工具)
4. [第二步：注册账号](#第二步注册账号)
5. [第三步：配置项目](#第三步配置项目)
6. [第四步：本地运行测试](#第四步本地运行测试)
7. [第五步：部署上线](#第五步部署上线)
8. [第六步：设置收款](#第六步设置收款)
9. [第七步：推广赚钱](#第七步推广赚钱)
10. [收入预期](#收入预期)

---

## 项目是什么

**一句话：** 用户上传一张自拍 → AI自动去掉背景 → 换上专业背景 → 生成职业头像。

**赚钱方式：**
- 免费版：每天1张（引流）
- Pro版：$4.99 一次性付款（20张）
- Business版：$14.99 一次性付款（100张）

**技术栈：**
- 前端：Next.js + Tailwind CSS
- AI：Hugging Face 免费API（背景移除）+ Pollinations.ai（AI背景生成）
- 部署：Vercel（免费）
- 收款：LemonSqueezy（国内可注册）

---

## 你需要准备什么

| 工具 | 用途 | 费用 |
|------|------|------|
| 电脑（Mac/Windows/Linux） | 开发用 | - |
| VS Code（代码编辑器） | 写代码 | 免费 |
| Node.js（v18+） | 运行项目 | 免费 |
| Git | 版本管理 | 免费 |
| GitHub 账号 | 存代码 | 免费 |
| Vercel 账号 | 部署网站 | 免费 |
| Hugging Face 账号 | AI模型 | 免费 |
| 域名（可选） | 你的网站地址 | ~50元/年 |

---

## 第一步：安装工具

### 1.1 安装 VS Code

1. 打开 https://code.visualstudio.com
2. 下载适合你系统的版本
3. 安装，一路下一步即可

### 1.2 安装 Node.js

1. 打开 https://nodejs.org
2. 下载 **LTS**（长期支持版）— 当前是 v22.x
3. 安装，一路下一步
4. 安装完后，打开终端（Mac: Terminal, Windows: CMD/PowerShell），输入：

```bash
node --version
# 应该显示类似 v22.x.x

npm --version
# 应该显示类似 10.x.x
```

如果都显示版本号，说明安装成功。

### 1.3 安装 Git

- **Mac**：打开终端，输入 `git --version`，如果没装会自动提示安装
- **Windows**：去 https://git-scm.com 下载安装

---

## 第二步：注册账号

### 2.1 注册 GitHub（存代码）

1. 打开 https://github.com
2. 点 Sign up，用邮箱注册
3. 记住你的用户名和密码

### 2.2 注册 Hugging Face（AI模型）

1. 打开 https://huggingface.co
2. 点 Sign Up，注册
3. 注册后，点右上角头像 → Settings → Access Tokens
4. 点 "New token"，名字随便写，权限选 "Read"
5. **复制这个 token**（长这样：`hf_xxxxxxxxxxxx`），保存好

### 2.3 注册 Vercel（部署网站）

1. 打开 https://vercel.com
2. 点 "Sign Up"，选 "Continue with GitHub"（用GitHub账号登录）
3. 授权即可

### 2.4 注册 LemonSqueezy（收款，后面再设置）

1. 打开 https://lemonsqueezy.com
2. 点 Sign Up，注册
3. 不需要公司资质，个人就能注册
4. 后面会教你详细设置

---

## 第三步：配置项目

### 3.1 下载项目代码

如果你是从我给你的文件开始：

1. 打开终端
2. 进入你想放项目的文件夹：
```bash
cd Desktop
```

3. 如果代码已经在 `headshot-ai` 文件夹里，直接进入：
```bash
cd headshot-ai
```

### 3.2 安装依赖

在项目文件夹里，运行：

```bash
npm install
```

这会下载所有需要的代码库。会看到一些警告，不用担心，只要没有红色 ERROR 就行。

### 3.3 创建环境变量文件

1. 在项目文件夹里，找到 `.env.local.example` 文件
2. 复制它，改名为 `.env.local`
3. 用 VS Code 打开 `.env.local`，把你的 Hugging Face token 填进去：

```
HUGGINGFACE_API_KEY=hf_你刚才复制的token
```

其他行暂时不用管，后面设置收款时再填。

---

## 第四步：本地运行测试

### 4.1 启动项目

在终端里运行：

```bash
npm run dev
```

你应该会看到类似这样的输出：
```
▲ Next.js 14.x.x
- Local: http://localhost:3000
```

### 4.2 打开浏览器

1. 打开 Chrome 或 Edge
2. 地址栏输入 `http://localhost:3000`
3. 你应该能看到 HeadshotAI 的首页！

### 4.3 测试功能

1. 点 "Create My Headshot Free →"
2. 上传一张你的自拍
3. 选一个背景颜色
4. 点 "✨ Create My Headshot"
5. 等待 10-30 秒
6. 看到结果后点下载

**如果出错了怎么办？**
- 看终端里有没有红色错误信息
- 最常见的是 Hugging Face API Key 没填对
- 也可能是模型正在加载，等 20 秒再试

### 4.4 停止运行

在终端按 `Ctrl + C` 停止。

---

## 第五步：部署上线

### 5.1 上传代码到 GitHub

1. 在 GitHub 上创建新仓库：
   - 打开 https://github.com/new
   - Repository name 填：`headshot-ai`
   - 选 Public
   - 不要勾选 "Add a README"
   - 点 Create repository

2. 在终端里运行（把 `你的GitHub用户名` 换成你的）：

```bash
git init
git add .
git commit -m "first commit"
git branch -M main
git remote add origin https://github.com/你的GitHub用户名/headshot-ai.git
git push -u origin main
```

### 5.2 在 Vercel 部署

1. 打开 https://vercel.com/dashboard
2. 点 "Add New..." → "Project"
3. 找到你的 `headshot-ai` 仓库，点 Import
4. 在 "Environment Variables" 里添加：
   - Name: `HUGGINGFACE_API_KEY`
   - Value: `hf_你的token`
5. 点 Deploy
6. 等待 1-2 分钟部署完成
7. 部署成功后会给你一个链接，类似 `headshot-ai-xxx.vercel.app`
8. 打开这个链接，你的网站就上线了！

### 5.3 绑定自己的域名（可选，推荐）

1. 去 Namecheap 或 Cloudflare 买一个域名（约 $10/年）
   - 推荐：`headshotai.com` 或类似的名字
2. 在 Vercel 项目设置里，点 "Domains"
3. 输入你的域名，点 Add
4. 按提示去你的域名注册商设置 DNS
5. 等待几分钟，你的域名就能访问了

---

## 第六步：设置收款

### 6.1 设置 LemonSqueezy

1. 登录 https://app.lemonsqueezy.com
2. 左侧菜单点 "Settings" → "Stores"
3. 点 "New store"，创建一个商店
   - 名字：HeadshotAI
   - 货币：USD
4. 创建产品：
   - 左侧点 "Products" → "New product"
   - 名称：HeadshotAI Pro
   - 价格：$4.99
   - 类型选 "Single payment"（一次性付款）
5. 创建后，点进产品详情，找到 Variant ID，复制保存
6. 去 Settings → API，创建 API Key，复制保存

### 6.2 配置环境变量

把 `.env.local` 更新：

```
HUGGINGFACE_API_KEY=hf_你的token
LEMONSQUEEZY_API_KEY=你的API Key
LEMONSQUEEZY_STORE_ID=你的Store ID
LEMONSQUEEZY_VARIANT_ID=你的Variant ID
```

然后在 Vercel 的项目设置里也添加这些环境变量，重新部署。

### 6.3 设置 Webhook（自动确认付款）

1. 在 LemonSqueezy → Settings → Webhooks
2. 点 "New webhook"
3. Endpoint URL 填：`https://你的域名.vercel.app/api/payment`
4. Signing Secret 随便生成一个，保存好
5. 事件选 "order_created"
6. 保存

---

## 第七步：推广赚钱

### 7.1 Product Hunt 首发（第1周）

Product Hunt 是科技产品发布平台，能给你带来第一批用户。

**发布步骤：**
1. 注册 https://www.producthunt.com
2. 点 "Submit" → 填写产品信息
3. 产品名：HeadshotAI
4. 标题建议：`Create professional headshots with AI — starting free`
5. 描述建议：
   > Transform any selfie into a professional headshot in 30 seconds. AI removes your background and adds studio-quality replacements. Free to start, no photographer needed.
6. 选一个好看的产品截图作为封面
7. 选发布时间（建议美东时间凌晨 12:00，即北京时间中午 12:00）

### 7.2 TikTok/小红书 发视频（持续做）

**视频创意和提示词：**

**视频1：Before/After 对比**
```
提示词：A split screen comparison. Left side: casual selfie of a young person 
in a messy room. Right side: the same person with a professional headshot, 
clean studio background, wearing business attire. Smooth transition effect 
between the two sides. Modern, clean editing style.
```

**视频2：过程展示**
```
提示词：Screen recording style video showing the process: uploading a selfie 
to a website, selecting a background color, clicking a button, and seeing 
the AI-generated professional headshot appear. Satisfying tech demo style 
with smooth animations.
```

**视频3：多种风格展示**
```
提示词：A grid of 6 different professional headshots, all generated from the 
same selfie, each with different backgrounds (white studio, blue gradient, 
office, city skyline, nature, dark). Quick cuts between each style. 
Modern tech showcase aesthetic.
```

**视频4：搞笑对比（最容易火）**
```
提示词：A person in pajamas taking a selfie while eating chips. Then dramatic 
zoom transition to a professional headshot of the same person in a suit, 
looking serious and professional. Funny contrast. Text overlay: 
"Me vs my LinkedIn photo".
```

**发布建议：**
- 标签：#AI #headshot #LinkedIn #career #tech #lifehack
- 每天发 1-2 个视频
- 不要只发一个账号，多开几个号发
- 参考 Jenni AI 的 "POV 你论文要到 deadline 了" 格式
- 做一个 "POV 你面试前 5 分钟才想起要头像" 的系列

### 7.3 SEO 优化（持续做）

在网站的每个页面加上这些关键词：

- `AI headshot generator free`
- `professional headshot AI`
- `LinkedIn photo generator`
- `AI headshot from selfie`
- `free professional headshot`
- `headshot AI online`

**方法：**
1. 在首页和各页面的 title、description 里自然嵌入这些词
2. 写几篇博客文章：
   - "How to Create a Professional Headshot with AI (Free Guide)"
   - "Best LinkedIn Photo Tips for 2026"
   - "AI Headshot vs Professional Photographer: Which is Better?"
3. 发到 Reddit（r/SideProject, r/InternetIsBeautiful, r/artificial）

### 7.4 Twitter/X 推广

发推模板：

**推文1（首发）**
```
🚀 Just launched HeadshotAI!

Upload a selfie → Get a professional headshot in 30 seconds

✓ AI-powered background removal
✓ Studio-quality backgrounds
✓ Starting free

Try it: [你的网站]

#AI #launch #headshot
```

**推文2（展示成果）**
```
I used AI to turn this selfie into 5 different professional headshots 🤯

1. White studio ✓
2. Office blur ✓
3. Blue gradient ✓
4. City skyline ✓
5. Nature ✓

All from one photo. All in 30 seconds.

Try it free → [你的网站]
```

**推文3（用户见证）**
```
"Saved me $300 and a trip to the studio" 

That's what users are saying about HeadshotAI.

Your phone camera + AI = professional headshot.

→ [你的网站]
```

---

## 收入预期

### 保守估算（6个月后）

| 来源 | 数量 | 单价 | 月收入 |
|------|------|------|--------|
| Pro 购买 | 100人/月 | $4.99 | $499 |
| Business 购买 | 20人/月 | $14.99 | $300 |
| **月总计** | | | **~$800** |

### 中等估算（12个月后）

| 来源 | 数量 | 单价 | 月收入 |
|------|------|------|--------|
| Pro 购买 | 500人/月 | $4.99 | $2,495 |
| Business 购买 | 100人/月 | $14.99 | $1,499 |
| **月总计** | | | **~$4,000** |

### 乐观估算（如果病毒式传播）

| 来源 | 数量 | 单价 | 月收入 |
|------|------|------|--------|
| Pro 购买 | 2000人/月 | $4.99 | $9,980 |
| Business 购买 | 500人/月 | $14.99 | $7,495 |
| **月总计** | | | **~$17,000** |

**关键变量：** 不是技术，是营销做得好不好。Jenni AI 做了 3 年才爆发，Starla 20 天就赚了 200 万。坚持发内容，等待爆发点。

---

## 常见问题

### Q: Hugging Face 免费额度够用吗？
A: 免费 tier 约 1000 次/小时。初期完全够用。有收入后可以升级 Pro ($9/月) 获得更多调用。

### Q: 我不会前端开发怎么办？
A: 代码我已经帮你写好了。你只需要按教程操作。想学的话，B站搜 "Next.js 入门教程"。

### Q: 网站被墙了吗？
A: 没有。Vercel + 自定义域名在中国大陆可以正常访问。你的用户是全球用户，不需要VPN。

### Q: LemonSqueezy 怎么提现？
A: LemonSqueezy 支持 PayPal 提现。你绑定 PayPal 账号即可。

### Q: 如果我想加新功能怎么办？
A: 比如加 "AI 换装"、"AI 背景虚化" 等。在代码基础上改就行，或者告诉我，我帮你加。

---

## 文件结构说明

```
headshot-ai/
├── app/
│   ├── globals.css          ← 全局样式
│   ├── layout.js            ← 网站框架（导航+页脚）
│   ├── page.js              ← 首页（Landing Page）
│   ├── app/
│   │   └── page.js          ← 核心功能页（上传+处理）
│   ├── pricing/
│   │   └── page.js          ← 价格页
│   └── api/
│       ├── remove-bg/
│       │   └── route.js     ← API：背景移除
│       └── generate-bg/
│           └── route.js     ← API：AI背景生成
├── package.json             ← 项目依赖
├── next.config.js           ← Next.js 配置
├── tailwind.config.js       ← 样式配置
├── postcss.config.js        ← CSS 处理配置
├── .env.local.example       ← 环境变量模板
└── .gitignore               ← Git 忽略文件
```

---

**你现在可以开始操作了！按照教程一步一步来，有任何问题随时问我。**
