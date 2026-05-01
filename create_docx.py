from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.style import WD_STYLE_TYPE

doc = Document()

# 设置默认字体
style = doc.styles['Normal']
font = style.font
font.name = 'Arial'
font.size = Pt(11)

# ============ 标题 ============
title = doc.add_heading('HeadshotAI — 保姆级教程', level=0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph('从零搭建 AI 专业头像生成器网站，面向全球用户赚钱', style='Normal').alignment = WD_ALIGN_PARAGRAPH.CENTER
doc.add_paragraph('')

# ============ 目录 ============
doc.add_heading('目录', level=1)
toc = [
    '第一章：项目概述 — 我们要做什么',
    '第二章：你需要准备什么',
    '第三章：注册所有账号（含截图指引）',
    '第四章：在你电脑上配置项目',
    '第五章：本地运行测试',
    '第六章：部署上线（让全世界能访问）',
    '第七章：设置收款（把钱收进来）',
    '第八章：推广赚钱（最重要！）',
    '第九章：收入预期与心态',
    '附录A：TikTok/短视频文案与AI提示词',
    '附录B：Twitter/Reddit推广文案',
    '附录C：常见问题FAQ',
]
for item in toc:
    doc.add_paragraph(item, style='List Number')

# ============ 第一章 ============
doc.add_page_break()
doc.add_heading('第一章：项目概述', level=1)

doc.add_heading('1.1 这个项目是做什么的？', level=2)
doc.add_paragraph('一句话总结：用户上传一张自拍 → AI自动去掉背景 → 换上专业背景 → 生成职业头像。')
doc.add_paragraph('')

p = doc.add_paragraph()
p.add_run('对标产品：').bold = True
doc.add_paragraph('PhotoAI.com — 月收入 $110,000+（一个人做的）', style='List Bullet')
doc.add_paragraph('HeadshotPro.com — 年收入数百万美元', style='List Bullet')
doc.add_paragraph('这些产品的核心就是"把拍专业写真从500块变成免费/5块钱"', style='List Bullet')

doc.add_heading('1.2 赚钱方式', level=2)
table = doc.add_table(rows=4, cols=3)
table.style = 'Table Grid'
table.cell(0, 0).text = '版本'
table.cell(0, 1).text = '价格'
table.cell(0, 2).text = '内容'
table.cell(1, 0).text = 'Free'
table.cell(1, 1).text = '$0'
table.cell(1, 2).text = '每天1张，引流用'
table.cell(2, 0).text = 'Pro'
table.cell(2, 1).text = '$4.99（一次性）'
table.cell(2, 2).text = '20张，AI背景，高清'
table.cell(3, 0).text = 'Business'
table.cell(3, 1).text = '$14.99（一次性）'
table.cell(3, 2).text = '100张，商用授权'

doc.add_heading('1.3 技术栈（全部免费）', level=2)
table2 = doc.add_table(rows=5, cols=3)
table2.style = 'Table Grid'
table2.cell(0, 0).text = '组件'
table2.cell(0, 1).text = '用什么'
table2.cell(0, 2).text = '费用'
table2.cell(1, 0).text = '前端框架'
table2.cell(1, 1).text = 'Next.js + Tailwind CSS'
table2.cell(1, 2).text = '免费'
table2.cell(2, 0).text = 'AI背景移除'
table2.cell(2, 1).text = 'Hugging Face RMBG-2.0'
table2.cell(2, 2).text = '免费'
table2.cell(3, 0).text = 'AI背景生成'
table2.cell(3, 1).text = 'Pollinations.ai'
table2.cell(3, 2).text = '免费，无需API Key'
table2.cell(4, 0).text = '部署'
table2.cell(4, 1).text = 'Vercel'
table2.cell(4, 2).text = '免费'

doc.add_heading('1.4 成功案例（真实数据）', level=2)
doc.add_paragraph('Danny Postma — 做了一个AI标题生成器，48小时赚了$16,000，后来卖给Jasper赚了几百万美元')
doc.add_paragraph('PhotoAI — 一个人做的AI写真工具，月收入$110,000+')
doc.add_paragraph('Jenni AI — 9人团队，年收入$500万，靠TikTok短视频营销爆发')
doc.add_paragraph('Starla — AI占星APP，20天赚了$200万，靠TikTok病毒传播')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('核心规律：技术不值钱，营销才值钱。把"贵的服务"用AI变便宜，就是钱。')
r.bold = True

# ============ 第二章 ============
doc.add_page_break()
doc.add_heading('第二章：你需要准备什么', level=1)

table3 = doc.add_table(rows=8, cols=3)
table3.style = 'Table Grid'
table3.cell(0, 0).text = '工具'
table3.cell(0, 1).text = '用途'
table3.cell(0, 2).text = '费用'
table3.cell(1, 0).text = '电脑（Mac/Windows/Linux）'
table3.cell(1, 1).text = '开发用'
table3.cell(1, 2).text = '你已经有了'
table3.cell(2, 0).text = 'VS Code'
table3.cell(2, 1).text = '代码编辑器'
table3.cell(2, 2).text = '免费'
table3.cell(3, 0).text = 'Node.js（v18+）'
table3.cell(3, 1).text = '运行项目'
table3.cell(3, 2).text = '免费'
table3.cell(4, 0).text = 'Git'
table3.cell(4, 1).text = '版本管理'
table3.cell(4, 2).text = '免费'
table3.cell(5, 0).text = 'GitHub 账号'
table3.cell(5, 1).text = '存代码'
table3.cell(5, 2).text = '免费'
table3.cell(6, 0).text = 'Vercel 账号'
table3.cell(6, 1).text = '部署网站'
table3.cell(6, 2).text = '免费'
table3.cell(7, 0).text = 'Hugging Face 账号'
table3.cell(7, 1).text = 'AI模型API'
table3.cell(7, 2).text = '免费'

# ============ 第三章 ============
doc.add_page_break()
doc.add_heading('第三章：注册所有账号', level=1)

doc.add_heading('3.1 注册 GitHub', level=2)
doc.add_paragraph('1. 打开 https://github.com')
doc.add_paragraph('2. 点 Sign up，用邮箱注册')
doc.add_paragraph('3. 记住你的用户名和密码')
doc.add_paragraph('4. 你已经有了（sanweisg），跳过')

doc.add_heading('3.2 注册 Hugging Face（拿AI API Key）', level=2)
doc.add_paragraph('1. 打开 https://huggingface.co')
doc.add_paragraph('2. 点 Sign Up，注册账号')
doc.add_paragraph('3. 注册后，点右上角头像 → Settings → Access Tokens')
doc.add_paragraph('4. 点 "New token"，名字随便写（比如 headshot-ai），权限选 "Read"')
doc.add_paragraph('5. 点 "Generate a token"')
doc.add_paragraph('6. 复制生成的 token（长这样：hf_xxxxxxxxxxxx）')
doc.add_paragraph('7. 保存好这个 token，后面要用！')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('⚠️ 重要：这个 token 只显示一次，一定要复制保存！')
r.bold = True
r.font.color.rgb = RGBColor(255, 0, 0)

doc.add_heading('3.3 注册 Vercel（部署网站）', level=2)
doc.add_paragraph('1. 打开 https://vercel.com')
doc.add_paragraph('2. 点 "Sign Up"')
doc.add_paragraph('3. 选 "Continue with GitHub"（用你的GitHub账号登录）')
doc.add_paragraph('4. 授权即可，不需要填其他信息')

doc.add_heading('3.4 注册 LemonSqueezy（收款，后面再设置）', level=2)
doc.add_paragraph('1. 打开 https://lemonsqueezy.com')
doc.add_paragraph('2. 点 Sign Up，用邮箱注册')
doc.add_paragraph('3. 不需要公司资质，个人就能注册')
doc.add_paragraph('4. 支持 PayPal 提现到中国')

# ============ 第四章 ============
doc.add_page_break()
doc.add_heading('第四章：在你电脑上配置项目', level=1)

doc.add_heading('4.1 安装 Node.js', level=2)
doc.add_paragraph('1. 打开 https://nodejs.org')
doc.add_paragraph('2. 下载 LTS（长期支持版）— 当前是 v22.x')
doc.add_paragraph('3. 安装，一路下一步')
doc.add_paragraph('4. 安装完后，打开终端验证：')
doc.add_paragraph('    node --version     # 应该显示 v22.x.x', style='List Bullet')
doc.add_paragraph('    npm --version      # 应该显示 10.x.x', style='List Bullet')

doc.add_heading('4.2 安装 VS Code', level=2)
doc.add_paragraph('1. 打开 https://code.visualstudio.com')
doc.add_paragraph('2. 下载适合你系统的版本')
doc.add_paragraph('3. 安装，一路下一步')

doc.add_heading('4.3 把代码拉到你电脑上', level=2)
doc.add_paragraph('代码已经在你的 GitHub 仓库里了！你只需要：')
doc.add_paragraph('')
doc.add_paragraph('1. 打开终端（Mac: Terminal, Windows: CMD 或 PowerShell）')
doc.add_paragraph('2. 运行以下命令：')
doc.add_paragraph('')

p = doc.add_paragraph()
r = p.add_run('cd Desktop\ngit clone https://github.com/sanweisg/headshot-ai.git\ncd headshot-ai\nnpm install')
r.font.name = 'Courier New'
r.font.size = Pt(10)

doc.add_paragraph('')
doc.add_paragraph('3. 等待 npm install 完成（可能需要1-3分钟）')
doc.add_paragraph('4. 看到 "added xxx packages" 就是成功了')

doc.add_heading('4.4 创建环境变量文件', level=2)
doc.add_paragraph('1. 在项目文件夹里，复制 .env.local.example 文件')
doc.add_paragraph('2. 改名为 .env.local（去掉 .example 后缀）')
doc.add_paragraph('3. 用 VS Code 打开 .env.local')
doc.add_paragraph('4. 把你的 Hugging Face token 填进去：')
doc.add_paragraph('')

p = doc.add_paragraph()
r = p.add_run('HUGGINGFACE_API_KEY=hf_你刚才复制的token')
r.font.name = 'Courier New'
r.font.size = Pt(10)

doc.add_paragraph('')
doc.add_paragraph('5. 保存文件')

# ============ 第五章 ============
doc.add_page_break()
doc.add_heading('第五章：本地运行测试', level=1)

doc.add_heading('5.1 启动项目', level=2)
doc.add_paragraph('在终端里运行：')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('npm run dev')
r.font.name = 'Courier New'
r.font.size = Pt(10)
doc.add_paragraph('')
doc.add_paragraph('你应该会看到：')
doc.add_paragraph('  ▲ Next.js 14.x.x')
doc.add_paragraph('  - Local: http://localhost:3000')

doc.add_heading('5.2 打开浏览器测试', level=2)
doc.add_paragraph('1. 打开 Chrome 或 Edge')
doc.add_paragraph('2. 地址栏输入 http://localhost:3000')
doc.add_paragraph('3. 你应该能看到 HeadshotAI 的首页！')
doc.add_paragraph('4. 点 "Create My Headshot Free →"')
doc.add_paragraph('5. 上传一张自拍')
doc.add_paragraph('6. 选一个背景颜色')
doc.add_paragraph('7. 点 "✨ Create My Headshot"')
doc.add_paragraph('8. 等待 10-30 秒')
doc.add_paragraph('9. 看到结果后点下载')

doc.add_heading('5.3 常见问题', level=2)
doc.add_paragraph('Q: 点了按钮没反应？')
doc.add_paragraph('A: 打开浏览器开发者工具（F12），看 Console 里有没有红色错误。最常见的原因是 Hugging Face API Key 没填对。')
doc.add_paragraph('')
doc.add_paragraph('Q: 提示 "AI model is loading"？')
doc.add_paragraph('A: Hugging Face 的模型需要预热，等 20 秒再试一次。')
doc.add_paragraph('')
doc.add_paragraph('Q: 停止运行？')
doc.add_paragraph('A: 在终端按 Ctrl + C')

# ============ 第六章 ============
doc.add_page_break()
doc.add_heading('第六章：部署上线', level=1)

doc.add_paragraph('这一步把你的网站放到互联网上，全世界都能访问。')

doc.add_heading('6.1 推送最新代码到 GitHub', level=2)
doc.add_paragraph('如果你修改了代码，需要推送到 GitHub：')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('git add .\ngit commit -m "update"\ngit push')
r.font.name = 'Courier New'
r.font.size = Pt(10)

doc.add_heading('6.2 在 Vercel 部署', level=2)
doc.add_paragraph('1. 打开 https://vercel.com/dashboard')
doc.add_paragraph('2. 点 "Add New..." → "Project"')
doc.add_paragraph('3. 找到 headshot-ai 仓库，点 Import')
doc.add_paragraph('4. 在 "Environment Variables" 里添加：')
doc.add_paragraph('   - Name: HUGGINGFACE_API_KEY')
doc.add_paragraph('   - Value: hf_你的token')
doc.add_paragraph('5. 点 Deploy')
doc.add_paragraph('6. 等待 1-2 分钟部署完成')
doc.add_paragraph('7. 部署成功后会给你一个链接，类似 headshot-ai-xxx.vercel.app')
doc.add_paragraph('8. 打开这个链接，你的网站就上线了！')

doc.add_heading('6.3 绑定自己的域名（可选，推荐）', level=2)
doc.add_paragraph('1. 去 Namecheap（https://namecheap.com）或 Cloudflare 买域名（约 $10/年）')
doc.add_paragraph('2. 推荐域名：headshotai.com 或类似的')
doc.add_paragraph('3. 在 Vercel 项目设置里点 "Domains"')
doc.add_paragraph('4. 输入你的域名，点 Add')
doc.add_paragraph('5. 按提示去域名注册商设置 DNS')
doc.add_paragraph('6. 等待几分钟，你的域名就能访问了')

# ============ 第七章 ============
doc.add_page_break()
doc.add_heading('第七章：设置收款', level=1)

doc.add_heading('7.1 为什么选 LemonSqueezy？', level=2)
doc.add_paragraph('• 国内可注册，不需要公司资质')
doc.add_paragraph('• 支持信用卡、PayPal 付款')
doc.add_paragraph('• 支持 PayPal 提现到中国')
doc.add_paragraph('• 费率 5-7%（比 Stripe 高，但门槛低）')

doc.add_heading('7.2 创建产品', level=2)
doc.add_paragraph('1. 登录 https://app.lemonsqueezy.com')
doc.add_paragraph('2. 左侧菜单点 "Settings" → "Stores"')
doc.add_paragraph('3. 点 "New store"，创建商店')
doc.add_paragraph('   - 名字：HeadshotAI')
doc.add_paragraph('   - 货币：USD')
doc.add_paragraph('4. 左侧点 "Products" → "New product"')
doc.add_paragraph('5. 创建产品：')
doc.add_paragraph('   - 名称：HeadshotAI Pro')
doc.add_paragraph('   - 价格：$4.99')
doc.add_paragraph('   - 类型：Single payment（一次性付款）')
doc.add_paragraph('6. 再创建一个：')
doc.add_paragraph('   - 名称：HeadshotAI Business')
doc.add_paragraph('   - 价格：$14.99')
doc.add_paragraph('   - 类型：Single payment')

doc.add_heading('7.3 获取 API 信息', level=2)
doc.add_paragraph('1. 点进 Pro 产品详情，找到 Variant ID，复制保存')
doc.add_paragraph('2. 去 Settings → API，创建 API Key，复制保存')
doc.add_paragraph('3. 去 Settings → Stores，找到 Store ID，复制保存')

doc.add_heading('7.4 配置到项目中', level=2)
doc.add_paragraph('1. 打开 .env.local 文件，添加：')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('LEMONSQUEEZY_API_KEY=你的API Key\nLEMONSQUEEZY_STORE_ID=你的Store ID\nLEMONSQUEEZY_VARIANT_ID=你的Variant ID')
r.font.name = 'Courier New'
r.font.size = Pt(10)
doc.add_paragraph('')
doc.add_paragraph('2. 在 Vercel 项目设置里也添加这些环境变量')
doc.add_paragraph('3. 重新部署')

# ============ 第八章 ============
doc.add_page_break()
doc.add_heading('第八章：推广赚钱（最重要！）', level=1)

p = doc.add_paragraph()
r = p.add_run('技术只占 20%，营销占 80%。这章决定了你能不能赚到钱。')
r.bold = True

doc.add_heading('8.1 Product Hunt 首发（第1周必做）', level=2)
doc.add_paragraph('Product Hunt 是全球科技产品发布平台，能给你带来第一批用户。')
doc.add_paragraph('')
doc.add_paragraph('步骤：')
doc.add_paragraph('1. 注册 https://www.producthunt.com')
doc.add_paragraph('2. 点 "Submit" → 填写产品信息')
doc.add_paragraph('3. 产品名：HeadshotAI')
doc.add_paragraph('4. 标题：Create professional headshots with AI — starting free')
doc.add_paragraph('5. 描述：')
doc.add_paragraph('   Transform any selfie into a professional headshot in 30 seconds. AI removes your background and adds studio-quality replacements. Free to start, no photographer needed.')
doc.add_paragraph('6. 选一张好看的产品截图作为封面')
doc.add_paragraph('7. 发布时间：美东时间凌晨 12:00（= 北京时间中午 12:00）')

doc.add_heading('8.2 TikTok / 短视频（持续做，最重要）', level=2)
doc.add_paragraph('这是 Jenni AI 从 $2K MRR 到 $5M ARR 的核心策略。')
doc.add_paragraph('')
doc.add_paragraph('视频创意1：Before/After 对比')
doc.add_paragraph('  内容：左边是普通自拍，右边是AI生成的职业照，加一个滑动转场')
doc.add_paragraph('  标签：#AIheadshot #LinkedIn #CareerTips #TechTok')
doc.add_paragraph('')
doc.add_paragraph('视频创意2：过程录屏')
doc.add_paragraph('  内容：录屏展示上传照片→选背景→生成头像的全过程')
doc.add_paragraph('  标签：#TechDemo #AI #ProductDemo')
doc.add_paragraph('')
doc.add_paragraph('视频创意3：搞笑对比（最容易火）')
doc.add_paragraph('  内容：穿着睡衣吃薯片自拍 → 转场 → 西装革履的职业照')
doc.add_paragraph('  文字：Me vs My LinkedIn Photo')
doc.add_paragraph('  标签：#LinkedIn #Funny #AI #MeVsMyLinkedIn')
doc.add_paragraph('')
doc.add_paragraph('视频创意4：POV系列')
doc.add_paragraph('  内容：POV 你面试前5分钟才想起要头像 → 用HeadshotAI 30秒搞定')
doc.add_paragraph('  标签：#POV #Interview #JobSearch #AI')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('发布频率：每天 1-2 个视频，坚持至少 30 天。')
r.bold = True

doc.add_heading('8.3 Twitter/X 推广', level=2)
doc.add_paragraph('推文模板1（Launch Day）：')
doc.add_paragraph('  🚀 Launching HeadshotAI today!')
doc.add_paragraph('  Upload a selfie → Get a professional headshot in 30 seconds')
doc.add_paragraph('  ✓ AI background removal')
doc.add_paragraph('  ✓ Studio-quality backgrounds')
doc.add_paragraph('  ✓ Starting free')
doc.add_paragraph('  Try it: [你的网站]')
doc.add_paragraph('')
doc.add_paragraph('推文模板2（数据分享）：')
doc.add_paragraph('  HeadshotAI Week 1 stats:')
doc.add_paragraph('  📸 Headshots created: 500')
doc.add_paragraph('  👥 Users: 300')
doc.add_paragraph('  💰 Revenue: $50')
doc.add_paragraph('  Building in public 🛠️')

doc.add_heading('8.4 Reddit 推广', level=2)
doc.add_paragraph('去这些 subreddit 发帖：')
doc.add_paragraph('• r/SideProject — 标题：I built an AI headshot generator — free to use!')
doc.add_paragraph('• r/InternetIsBeautiful — 标题：Free AI tool that turns your selfie into a professional headshot')
doc.add_paragraph('• r/artificial — 标题：I used open-source AI models to build a headshot generator')

doc.add_heading('8.5 SEO 优化（长期）', level=2)
doc.add_paragraph('在网站的每个页面加上这些关键词：')
doc.add_paragraph('• AI headshot generator free')
doc.add_paragraph('• professional headshot AI')
doc.add_paragraph('• LinkedIn photo generator')
doc.add_paragraph('• AI headshot from selfie')
doc.add_paragraph('• free professional headshot')

doc.add_heading('8.6 小红书推广', level=2)
doc.add_paragraph('标题：用AI 30秒生成专业头像！免费！')
doc.add_paragraph('正文：')
doc.add_paragraph('  姐妹们！！我发现了一个超好用的AI工具')
doc.add_paragraph('  上传一张自拍 → 30秒生成专业头像！')
doc.add_paragraph('  ✅ 去背景 ✅ 换专业背景 ✅ 多种风格 ✅ 免费！')
doc.add_paragraph('  标签：#AI #头像 #职业照 #LinkedIn #免费工具')

# ============ 第九章 ============
doc.add_page_break()
doc.add_heading('第九章：收入预期与心态', level=1)

doc.add_heading('9.1 收入预期', level=2)
table4 = doc.add_table(rows=4, cols=4)
table4.style = 'Table Grid'
table4.cell(0, 0).text = '时间'
table4.cell(0, 1).text = '月用户'
table4.cell(0, 2).text = '月收入'
table4.cell(0, 3).text = '说明'
table4.cell(1, 0).text = '第1-3月'
table4.cell(1, 1).text = '100-1000'
table4.cell(1, 2).text = '$0-500'
table4.cell(1, 3).text = 'Product Hunt + TikTok 起步期'
table4.cell(2, 0).text = '第3-6月'
table4.cell(2, 1).text = '1000-5000'
table4.cell(2, 2).text = '$500-3000'
table4.cell(2, 3).text = 'SEO + 口碑开始见效'
table4.cell(3, 0).text = '第6-12月'
table4.cell(3, 1).text = '5000-20000'
table4.cell(3, 2).text = '$3000-10000+'
table4.cell(3, 3).text = '如果营销做得好'

doc.add_heading('9.2 心态建议', level=2)
doc.add_paragraph('1. 前3个月可能没有收入，这是正常的。Jenni AI 做了3年才爆发。')
doc.add_paragraph('2. 坚持每天发1-2个短视频，至少坚持30天。')
doc.add_paragraph('3. 不要纠结技术细节，先把产品推出去，边做边优化。')
doc.add_paragraph('4. 关注数据：每天多少人访问？多少人上传照片？多少人付费？')
doc.add_paragraph('5. 如果3个月后完全没效果，可以考虑换方向。但大概率不会。')

doc.add_heading('9.3 最坏和最好的情况', level=2)
p = doc.add_paragraph()
r = p.add_run('最坏情况：')
r.bold = True
doc.add_paragraph('3个月没做起来，损失的只是时间（零金钱损失）。但你学到了：Next.js开发、AI API调用、产品营销、SEO。这些技能终身有用。')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('最好情况：')
r.bold = True
doc.add_paragraph('像 Starla 一样爆发，一个月赚几十万。或者像 Jenni AI 一样持续增长，一年后月入几万甚至十几万美元。')

# ============ 附录A ============
doc.add_page_break()
doc.add_heading('附录A：TikTok/短视频 AI 视频提示词', level=1)
doc.add_paragraph('以下提示词可直接用于 Runway、Pika、可灵 等 AI 视频生成工具。')
doc.add_paragraph('')

doc.add_heading('视频1：Before/After 对比', level=2)
doc.add_paragraph('A cinematic split-screen transformation video. LEFT SIDE: A young person in casual clothes taking a selfie in a messy bedroom, natural lighting. SMOOTH TRANSITION with a modern swipe effect. RIGHT SIDE: The same person now has a professional headshot, wearing a blazer, clean studio background, confident smile. Style: Modern tech product demo, clean editing.')

doc.add_heading('视频2：过程录屏', level=2)
doc.add_paragraph('Screen recording of a sleek dark-themed website. A cursor drags and drops a casual selfie photo into an upload zone. The interface shows background color options. A glowing "Create" button is clicked. A loading spinner appears for 2 seconds, then a professional headshot appears with a confetti animation. Style: Clean UI demo, dark mode.')

doc.add_heading('视频3：搞笑对比', level=2)
doc.add_paragraph('A person in pajamas, messy hair, eating chips on a couch, taking a selfie with a goofy expression. Suddenly a dramatic zoom effect with whoosh sound. The same person now appears in a professional headshot, wearing a suit, confident smile, studio lighting. Text overlay: "Me vs My LinkedIn Photo". Style: Comedy skit, dramatic contrast.')

doc.add_heading('视频4：POV面试前', level=2)
doc.add_paragraph('POV style video. A stressed young professional looking at their phone realizing they need a professional headshot for their job application in 5 minutes. Frantically searching on phone. Then discovering the website. Uploading a selfie. 30 seconds later: professional headshot ready. Person smiling with relief. TikTok style vertical format.')

# ============ 附录B ============
doc.add_page_break()
doc.add_heading('附录B：Twitter/Reddit 推广文案', level=1)

doc.add_heading('Twitter 推文模板', level=2)
doc.add_paragraph('推文1（Launch）：')
doc.add_paragraph('🚀 Launching HeadshotAI today!\nUpload a selfie → Get a professional headshot in 30 seconds\n✓ AI background removal\n✓ Studio-quality backgrounds\n✓ Starting free\nTry it: [link] #AI #launch #headshot')
doc.add_paragraph('')
doc.add_paragraph('推文2（Thread）：')
doc.add_paragraph('I just built an AI headshot generator in a weekend.\nHere\'s how (and what I learned) 🧵\n\n1/ The idea: Professional headshots cost $200-500. AI can do it for free.\n\n2/ Tech stack: Next.js + Hugging Face RMBG-2.0 + Pollinations.ai + Vercel\n\n3/ Total cost: $0\nTime: 2 days\nRevenue potential: $5000+/month\n\n4/ The formula: Find an expensive service → Replace it with AI → Make it 10x cheaper → Market it well')
doc.add_paragraph('')
doc.add_paragraph('推文3（Social Proof）：')
doc.add_paragraph('"Saved me $300 and a trip to the studio"\nThat\'s what users are saying about HeadshotAI.\nYour phone camera + AI = professional headshot.')

doc.add_heading('Reddit 帖子模板', level=2)
doc.add_paragraph('r/SideProject：')
doc.add_paragraph('Title: I built an AI headshot generator — free to use, looking for feedback!')
doc.add_paragraph('Body: Hey everyone! I built HeadshotAI — a tool that turns your selfie into a professional headshot using AI. It\'s free to use (1/day), and Pro is just $4.99. I\'d love your honest feedback. Link: [your website]')

# ============ 附录C ============
doc.add_page_break()
doc.add_heading('附录C：常见问题 FAQ', level=1)

doc.add_heading('Q: Hugging Face 免费额度够用吗？', level=2)
doc.add_paragraph('A: 免费 tier 约 1000 次/小时。初期完全够用。有收入后可以升级 Pro ($9/月) 获得更多调用。')

doc.add_heading('Q: 我不会前端开发怎么办？', level=2)
doc.add_paragraph('A: 代码已经帮你写好了，你只需要按教程操作。想学的话，B站搜 "Next.js 入门教程"。')

doc.add_heading('Q: 网站在中国能访问吗？', level=2)
doc.add_paragraph('A: 你的网站部署在 Vercel 上，面向全球用户。你自己的管理操作不需要VPN。')

doc.add_heading('Q: LemonSqueezy 怎么提现？', level=2)
doc.add_paragraph('A: LemonSqueezy 支持 PayPal 提现。你绑定 PayPal 账号即可，PayPal 可以提现到中国银行卡。')

doc.add_heading('Q: 如果我想加新功能怎么办？', level=2)
doc.add_paragraph('A: 比如加 "AI 换装"、"AI 背景虚化" 等。在代码基础上改就行。或者问AI助手帮你加。')

doc.add_heading('Q: 域名一定要买吗？', level=2)
doc.add_paragraph('A: 不一定。Vercel 会给你一个免费的 xxx.vercel.app 域名。但自己的域名更专业，也更利于SEO，建议买一个（约50元/年）。')

doc.add_heading('Q: 项目文件结构是怎样的？', level=2)
doc.add_paragraph('headshot-ai/')
doc.add_paragraph('  ├── app/')
doc.add_paragraph('  │   ├── globals.css          ← 全局样式')
doc.add_paragraph('  │   ├── layout.js            ← 网站框架（导航+页脚）')
doc.add_paragraph('  │   ├── page.js              ← 首页')
doc.add_paragraph('  │   ├── app/page.js          ← 核心功能页')
doc.add_paragraph('  │   ├── pricing/page.js      ← 价格页')
doc.add_paragraph('  │   └── api/')
doc.add_paragraph('  │       ├── remove-bg/       ← 背景移除API')
doc.add_paragraph('  │       └── generate-bg/     ← AI背景生成API')
doc.add_paragraph('  ├── package.json')
doc.add_paragraph('  ├── TUTORIAL.md              ← 教程')
doc.add_paragraph('  └── MARKETING.md             ← 推广手册')

# ============ 结尾 ============
doc.add_page_break()
doc.add_heading('开始行动吧！', level=1)
doc.add_paragraph('')
doc.add_paragraph('你已经有了：')
doc.add_paragraph('✅ 完整的代码（在你的 GitHub 仓库里）')
doc.add_paragraph('✅ 详细的教程（本文档）')
doc.add_paragraph('✅ 推广文案和视频提示词')
doc.add_paragraph('✅ 收入预期和心态建议')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('现在只差你的行动了。')
r.bold = True
r.font.size = Pt(14)
doc.add_paragraph('')
doc.add_paragraph('第一步：注册 Hugging Face，拿到 API Key')
doc.add_paragraph('第二步：在 Vercel 部署')
doc.add_paragraph('第三步：Product Hunt 发布')
doc.add_paragraph('第四步：每天发 1-2 个 TikTok 视频')
doc.add_paragraph('')
doc.add_paragraph('记住：Danny Postma 几天就赚了 $16,000。Jenni AI 做了3年才爆发。坚持就是胜利。')
doc.add_paragraph('')
p = doc.add_paragraph()
r = p.add_run('祝你成功！🚀')
r.bold = True
r.font.size = Pt(16)

# 保存文档
doc.save('/root/.openclaw/workspace/headshot-ai/HeadshotAI-保姆级教程.docx')
print("✅ Word 文档已生成！")
