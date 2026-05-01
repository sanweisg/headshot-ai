#!/bin/bash
echo "🚀 开始创建 HeadshotAI 项目..."
echo ""

# 创建目录结构
mkdir -p app/app
mkdir -p app/pricing
mkdir -p app/api/remove-bg
mkdir -p app/api/generate-bg

# === package.json ===
cat > package.json << 'EOF'
{
  "name": "headshot-ai",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "next dev",
    "build": "next build",
    "start": "next start"
  },
  "dependencies": {
    "next": "^14.2.0",
    "react": "^18.3.0",
    "react-dom": "^18.3.0"
  },
  "devDependencies": {
    "autoprefixer": "^10.4.0",
    "postcss": "^8.4.0",
    "tailwindcss": "^3.4.0"
  }
}
EOF

# === next.config.js ===
cat > next.config.js << 'EOF'
/** @type {import('next').NextConfig} */
const nextConfig = {
  images: {
    domains: ['image.pollinations.ai'],
  },
}
module.exports = nextConfig
EOF

# === tailwind.config.js ===
cat > tailwind.config.js << 'EOF'
/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './app/**/*.{js,ts,jsx,tsx}',
    './components/**/*.{js,ts,jsx,tsx}',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#6366f1',
        'primary-dark': '#4f46e5',
        dark: '#0f172a',
        'dark-card': '#1e293b',
      },
    },
  },
  plugins: [],
}
EOF

# === postcss.config.js ===
cat > postcss.config.js << 'EOF'
module.exports = {
  plugins: {
    tailwindcss: {},
    autoprefixer: {},
  },
}
EOF

# === .env.local.example ===
cat > .env.local.example << 'EOF'
HUGGINGFACE_API_KEY=hf_xxxxxxxxxxxxxxxxxxxxxxxx
LEMONSQUEEZY_API_KEY=your_api_key
LEMONSQUEEZY_STORE_ID=your_store_id
LEMONSQUEEZY_VARIANT_ID=your_variant_id
EOF

# === .gitignore ===
cat > .gitignore << 'EOF'
node_modules/
.next/
.env.local
.env
.DS_Store
EOF

# === app/globals.css ===
cat > app/globals.css << 'EOF'
@tailwind base;
@tailwind components;
@tailwind utilities;

* { margin: 0; padding: 0; box-sizing: border-box; }

body {
  background: #0f172a;
  color: #e2e8f0;
  font-family: -apple-system, BlinkMacSystemFont, 'Segoe UI', Roboto, sans-serif;
}

.gradient-text {
  background: linear-gradient(135deg, #818cf8, #c084fc, #f472b6);
  -webkit-background-clip: text;
  -webkit-text-fill-color: transparent;
  background-clip: text;
}

.btn-primary {
  background: linear-gradient(135deg, #6366f1, #8b5cf6);
  padding: 14px 32px;
  border-radius: 12px;
  font-weight: 600;
  font-size: 18px;
  color: white;
  border: none;
  cursor: pointer;
  transition: all 0.3s;
  display: inline-block;
  text-decoration: none;
}
.btn-primary:hover {
  transform: translateY(-2px);
  box-shadow: 0 8px 30px rgba(99, 102, 241, 0.4);
}

.card {
  background: #1e293b;
  border: 1px solid #334155;
  border-radius: 16px;
  padding: 24px;
  transition: all 0.3s;
}
.card:hover {
  border-color: #6366f1;
  transform: translateY(-4px);
}

.upload-zone {
  border: 2px dashed #475569;
  border-radius: 16px;
  padding: 48px;
  text-align: center;
  cursor: pointer;
  transition: all 0.3s;
}
.upload-zone:hover, .upload-zone.dragging {
  border-color: #6366f1;
  background: rgba(99, 102, 241, 0.05);
}

.spinner {
  border: 3px solid #334155;
  border-top: 3px solid #6366f1;
  border-radius: 50%;
  width: 40px;
  height: 40px;
  animation: spin 1s linear infinite;
}
@keyframes spin { to { transform: rotate(360deg); } }

.bg-option {
  width: 64px;
  height: 64px;
  border-radius: 12px;
  cursor: pointer;
  border: 3px solid transparent;
  transition: all 0.2s;
}
.bg-option:hover, .bg-option.selected {
  border-color: #6366f1;
  transform: scale(1.1);
}
EOF

# === app/layout.js ===
cat > app/layout.js << 'EOF'
import './globals.css'

export const metadata = {
  title: 'HeadshotAI - Create Professional Headshots with AI',
  description: 'Transform your selfie into a professional headshot in seconds. AI-powered, studio quality, starting free.',
  openGraph: {
    title: 'HeadshotAI - Professional AI Headshots',
    description: 'Get studio-quality headshots from your phone. No photographer needed.',
    type: 'website',
  },
}

export default function RootLayout({ children }) {
  return (
    <html lang="en">
      <body>
        <nav className="fixed top-0 w-full bg-dark/80 backdrop-blur-md z-50 border-b border-slate-800">
          <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
            <a href="/" className="text-2xl font-bold gradient-text">HeadshotAI</a>
            <div className="flex items-center gap-6">
              <a href="/#pricing" className="text-slate-300 hover:text-white transition">Pricing</a>
              <a href="/app" className="btn-primary !py-2 !px-5 !text-sm">Try Free →</a>
            </div>
          </div>
        </nav>
        <main className="pt-20">{children}</main>
        <footer className="border-t border-slate-800 mt-20">
          <div className="max-w-6xl mx-auto px-6 py-12 text-center text-slate-500">
            <p className="text-lg font-bold gradient-text mb-4">HeadshotAI</p>
            <p>Professional headshots, powered by AI.</p>
            <p className="mt-4 text-sm">© 2026 HeadshotAI. All rights reserved.</p>
          </div>
        </footer>
      </body>
    </html>
  )
}
EOF

# === app/page.js ===
cat > app/page.js << 'EOF'
export default function Home() {
  return (
    <div>
      <section className="max-w-6xl mx-auto px-6 py-20 text-center">
        <div className="inline-block px-4 py-2 bg-primary/10 border border-primary/30 rounded-full text-sm text-primary mb-8">
          ✨ AI-Powered · Studio Quality · Start Free
        </div>
        <h1 className="text-5xl md:text-7xl font-bold mb-6 leading-tight">
          Professional Headshots<br />
          <span className="gradient-text">in 30 Seconds</span>
        </h1>
        <p className="text-xl text-slate-400 max-w-2xl mx-auto mb-10">
          Upload a selfie. Get studio-quality professional headshots.<br />
          No photographer. No waiting. Starting free.
        </p>
        <div className="flex justify-center gap-4">
          <a href="/app" className="btn-primary text-lg">Create My Headshot Free →</a>
        </div>
        <div className="mt-16 max-w-4xl mx-auto">
          <div className="grid md:grid-cols-2 gap-8">
            <div className="card text-center">
              <div className="text-sm text-slate-500 mb-3">📱 BEFORE</div>
              <div className="w-48 h-48 mx-auto rounded-2xl bg-slate-700 flex items-center justify-center text-6xl">🤳</div>
              <p className="mt-4 text-slate-400">Your everyday selfie</p>
            </div>
            <div className="card text-center border-primary/50">
              <div className="text-sm text-primary mb-3">✨ AFTER</div>
              <div className="w-48 h-48 mx-auto rounded-2xl bg-gradient-to-br from-primary/20 to-purple-500/20 flex items-center justify-center text-6xl">👔</div>
              <p className="mt-4 text-white font-medium">Professional headshot</p>
            </div>
          </div>
        </div>
      </section>

      <section className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">Why <span className="gradient-text">HeadshotAI</span>?</h2>
        <div className="grid md:grid-cols-3 gap-8">
          <div className="card text-center">
            <div className="text-4xl mb-4">⚡</div>
            <h3 className="text-xl font-bold mb-2">30 Seconds</h3>
            <p className="text-slate-400">Upload a selfie, get your headshot in 30 seconds. No waiting for a photographer.</p>
          </div>
          <div className="card text-center">
            <div className="text-4xl mb-4">💰</div>
            <h3 className="text-xl font-bold mb-2">$0 to Start</h3>
            <p className="text-slate-400">Professional headshots cost $200-500. We start free. Pro version just $4.99.</p>
          </div>
          <div className="card text-center">
            <div className="text-4xl mb-4">🔒</div>
            <h3 className="text-xl font-bold mb-2">Privacy First</h3>
            <p className="text-slate-400">Your photos are processed and immediately deleted. We never store your images.</p>
          </div>
        </div>
      </section>

      <section className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">Three Steps. That's It.</h2>
        <div className="grid md:grid-cols-3 gap-8">
          <div className="card text-center">
            <div className="w-12 h-12 rounded-full bg-primary text-white flex items-center justify-center text-xl font-bold mx-auto mb-4">1</div>
            <h3 className="text-xl font-bold mb-2">Upload</h3>
            <p className="text-slate-400">Take or upload a selfie. Any phone camera works.</p>
          </div>
          <div className="card text-center">
            <div className="w-12 h-12 rounded-full bg-primary text-white flex items-center justify-center text-xl font-bold mx-auto mb-4">2</div>
            <h3 className="text-xl font-bold mb-2">Choose Style</h3>
            <p className="text-slate-400">Pick a background: studio, office, gradient, or creative.</p>
          </div>
          <div className="card text-center">
            <div className="w-12 h-12 rounded-full bg-primary text-white flex items-center justify-center text-xl font-bold mx-auto mb-4">3</div>
            <h3 className="text-xl font-bold mb-2">Download</h3>
            <p className="text-slate-400">Download your professional headshot. Use it anywhere.</p>
          </div>
        </div>
        <div className="text-center mt-10">
          <a href="/app" className="btn-primary">Try It Now — It's Free →</a>
        </div>
      </section>

      <section id="pricing" className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">Simple Pricing</h2>
        <div className="grid md:grid-cols-2 gap-8 max-w-3xl mx-auto">
          <div className="card">
            <h3 className="text-xl font-bold mb-2">Free</h3>
            <div className="text-4xl font-bold mb-4">$0</div>
            <ul className="space-y-3 text-slate-400 mb-8">
              <li>✓ 1 headshot per day</li>
              <li>✓ Background removal</li>
              <li>✓ Solid color backgrounds</li>
              <li>✓ Standard quality</li>
            </ul>
            <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">Get Started Free</a>
          </div>
          <div className="card border-primary relative">
            <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-4 py-1 bg-primary rounded-full text-sm font-bold">POPULAR</div>
            <h3 className="text-xl font-bold mb-2">Pro</h3>
            <div className="text-4xl font-bold mb-1">$4.99</div>
            <div className="text-slate-500 mb-4">one-time payment</div>
            <ul className="space-y-3 text-slate-400 mb-8">
              <li>✓ 20 headshots</li>
              <li>✓ AI-generated backgrounds</li>
              <li>✓ All professional styles</li>
              <li>✓ HD quality</li>
              <li>✓ Commercial use</li>
            </ul>
            <a href="/app" className="block text-center btn-primary">Get Pro →</a>
          </div>
        </div>
      </section>

      <section className="max-w-6xl mx-auto px-6 py-20 text-center">
        <div className="card max-w-3xl mx-auto bg-gradient-to-br from-primary/10 to-purple-500/10 border-primary/30">
          <h2 className="text-3xl font-bold mb-4">Ready for Your Professional Headshot?</h2>
          <p className="text-slate-400 mb-8">Join thousands of professionals who upgraded their image with AI.</p>
          <a href="/app" className="btn-primary text-lg">Create My Headshot — Free →</a>
        </div>
      </section>
    </div>
  )
}
EOF

# === app/app/page.js ===
cat > app/app/page.js << 'APPEOF'
'use client'
import { useState, useRef, useCallback } from 'react'

const BACKGROUNDS = {
  solid: [
    { id: 'white', label: 'White', color: '#ffffff' },
    { id: 'gray', label: 'Gray', color: '#e2e8f0' },
    { id: 'blue', label: 'Blue', color: '#3b82f6' },
    { id: 'navy', label: 'Navy', color: '#1e3a5f' },
    { id: 'black', label: 'Black', color: '#111827' },
  ],
  gradient: [
    { id: 'g1', label: 'Purple', css: 'linear-gradient(135deg, #667eea, #764ba2)' },
    { id: 'g2', label: 'Blue', css: 'linear-gradient(135deg, #2193b0, #6dd5ed)' },
    { id: 'g3', label: 'Warm', css: 'linear-gradient(135deg, #f093fb, #f5576c)' },
    { id: 'g4', label: 'Dark', css: 'linear-gradient(135deg, #0f2027, #203a43, #2c5364)' },
  ],
  ai: [
    { id: 'ai1', label: 'Office', prompt: 'modern office background, blurred, professional photography' },
    { id: 'ai2', label: 'Studio', prompt: 'professional photo studio background, soft lighting, gray' },
    { id: 'ai3', label: 'City', prompt: 'city skyline background, blurred, golden hour, professional' },
    { id: 'ai4', label: 'Nature', prompt: 'beautiful nature background, blurred, green, professional' },
  ],
}

export default function AppPage() {
  const [step, setStep] = useState('upload')
  const [originalImage, setOriginalImage] = useState(null)
  const [processedImage, setProcessedImage] = useState(null)
  const [selectedBg, setSelectedBg] = useState({ type: 'solid', id: 'white' })
  const [isDragging, setIsDragging] = useState(false)
  const [error, setError] = useState(null)
  const fileInputRef = useRef(null)

  const handleFile = useCallback((file) => {
    if (!file) return
    if (!file.type.startsWith('image/')) { setError('Please upload an image file'); return }
    if (file.size > 10 * 1024 * 1024) { setError('File too large. Max 10MB.'); return }
    setError(null)
    const reader = new FileReader()
    reader.onload = (e) => { setOriginalImage(e.target.result); setProcessedImage(null); setStep('upload') }
    reader.readAsDataURL(file)
  }, [])

  const handleDrop = useCallback((e) => {
    e.preventDefault(); setIsDragging(false)
    handleFile(e.dataTransfer.files[0])
  }, [handleFile])

  const processHeadshot = async () => {
    if (!originalImage) return
    const today = new Date().toDateString()
    const stored = JSON.parse(localStorage.getItem('headshot_usage') || '{}')
    const isPro = localStorage.getItem('headshot_pro') === 'true'
    if (!isPro && stored.date === today && stored.count >= 1) {
      setError('Free limit reached (1/day). Upgrade to Pro for unlimited.')
      return
    }
    setStep('processing'); setError(null)
    try {
      const res = await fetch('/api/remove-bg', {
        method: 'POST', headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ image: originalImage }),
      })
      if (!res.ok) { const err = await res.json(); throw new Error(err.error || 'Failed') }
      const { processedImage: cutout } = await res.json()
      const finalImage = await compositeImage(cutout, selectedBg)
      setProcessedImage(finalImage); setStep('result')
      const newUsage = { date: today, count: (stored.date === today ? stored.count : 0) + 1 }
      localStorage.setItem('headshot_usage', JSON.stringify(newUsage))
    } catch (err) { setError(err.message); setStep('upload') }
  }

  const compositeImage = async (cutoutDataUrl, bg) => {
    return new Promise((resolve) => {
      const canvas = document.createElement('canvas')
      const ctx = canvas.getContext('2d')
      const img = new Image()
      img.onload = () => {
        canvas.width = img.width; canvas.height = img.height
        if (bg.type === 'solid') {
          const color = BACKGROUNDS.solid.find(b => b.id === bg.id)
          ctx.fillStyle = color?.color || '#ffffff'
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        } else if (bg.type === 'gradient') {
          const gradient = ctx.createLinearGradient(0, 0, canvas.width, canvas.height)
          gradient.addColorStop(0, '#667eea'); gradient.addColorStop(1, '#764ba2')
          ctx.fillStyle = gradient
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        } else {
          ctx.fillStyle = '#f0f0f0'
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        }
        ctx.drawImage(img, 0, 0)
        resolve(canvas.toDataURL('image/png'))
      }
      img.src = cutoutDataUrl
    })
  }

  const downloadImage = () => {
    if (!processedImage) return
    const link = document.createElement('a')
    link.download = 'headshot.png'; link.href = processedImage; link.click()
  }

  return (
    <div className="max-w-6xl mx-auto px-6 py-12">
      <h1 className="text-3xl font-bold text-center mb-8">
        Create Your <span className="gradient-text">Professional Headshot</span>
      </h1>
      {error && (
        <div className="max-w-2xl mx-auto mb-6 p-4 bg-red-500/10 border border-red-500/30 rounded-xl text-red-400 text-center">{error}</div>
      )}
      {step === 'upload' && (
        <div className="max-w-2xl mx-auto">
          <div className={`upload-zone ${isDragging ? 'dragging' : ''}`}
            onDragOver={(e) => { e.preventDefault(); setIsDragging(true) }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}>
            {originalImage ? (
              <div>
                <img src={originalImage} alt="Your photo" className="max-h-64 mx-auto rounded-xl mb-4" />
                <p className="text-slate-400">Click or drag to change photo</p>
              </div>
            ) : (
              <div>
                <div className="text-6xl mb-4">📸</div>
                <p className="text-xl font-medium mb-2">Drop your selfie here</p>
                <p className="text-slate-400">or click to browse · JPG, PNG · Max 10MB</p>
              </div>
            )}
          </div>
          <input ref={fileInputRef} type="file" accept="image/*" className="hidden" onChange={(e) => handleFile(e.target.files[0])} />
          {originalImage && (
            <div className="mt-8">
              <h3 className="text-lg font-bold mb-4">Choose Background</h3>
              <div className="mb-4">
                <p className="text-sm text-slate-500 mb-2">Solid Colors</p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.solid.map(bg => (
                    <div key={bg.id} className={`bg-option ${selectedBg.type === 'solid' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      style={{ background: bg.color }} onClick={() => setSelectedBg({ type: 'solid', id: bg.id })} title={bg.label} />
                  ))}
                </div>
              </div>
              <div className="mb-4">
                <p className="text-sm text-slate-500 mb-2">Gradients</p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.gradient.map(bg => (
                    <div key={bg.id} className={`bg-option ${selectedBg.type === 'gradient' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      style={{ background: bg.css }} onClick={() => setSelectedBg({ type: 'gradient', id: bg.id })} title={bg.label} />
                  ))}
                </div>
              </div>
              <div className="mb-6">
                <p className="text-sm text-slate-500 mb-2">AI Backgrounds <span className="text-primary text-xs">(Pro)</span></p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.ai.map(bg => (
                    <div key={bg.id} className={`bg-option bg-slate-700 flex items-center justify-center text-xs ${selectedBg.type === 'ai' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      onClick={() => setSelectedBg({ type: 'ai', id: bg.id })} title={bg.label}>{bg.label}</div>
                  ))}
                </div>
              </div>
              <button className="btn-primary w-full text-center" onClick={processHeadshot}>✨ Create My Headshot</button>
            </div>
          )}
        </div>
      )}
      {step === 'processing' && (
        <div className="max-w-2xl mx-auto text-center py-20">
          <div className="spinner mx-auto mb-6"></div>
          <h2 className="text-2xl font-bold mb-2">Creating Your Headshot...</h2>
          <p className="text-slate-400">AI is removing the background and applying your style.</p>
          <p className="text-slate-500 text-sm mt-2">This usually takes 10-30 seconds</p>
        </div>
      )}
      {step === 'result' && processedImage && (
        <div className="max-w-3xl mx-auto text-center">
          <div className="text-6xl mb-4">🎉</div>
          <h2 className="text-2xl font-bold mb-6">Your Headshot is Ready!</h2>
          <div className="card inline-block p-4 mb-8">
            <img src={processedImage} alt="Your headshot" className="max-h-96 rounded-xl" />
          </div>
          <div className="flex justify-center gap-4">
            <button className="btn-primary" onClick={downloadImage}>⬇️ Download Headshot</button>
            <button className="py-3 px-6 border border-slate-600 rounded-xl hover:border-primary transition"
              onClick={() => { setOriginalImage(null); setProcessedImage(null); setStep('upload') }}>🔄 Create Another</button>
          </div>
        </div>
      )}
    </div>
  )
}
APPEOF

# === app/pricing/page.js ===
cat > app/pricing/page.js << 'EOF'
export default function PricingPage() {
  return (
    <div className="max-w-6xl mx-auto px-6 py-20">
      <h1 className="text-4xl font-bold text-center mb-4">Simple, <span className="gradient-text">Fair</span> Pricing</h1>
      <p className="text-center text-slate-400 mb-12 max-w-xl mx-auto">Start free. Pay only when you need more. No subscriptions, no tricks.</p>
      <div className="grid md:grid-cols-3 gap-8 max-w-4xl mx-auto">
        <div className="card">
          <h3 className="text-xl font-bold mb-2">Free</h3>
          <div className="text-4xl font-bold mb-1">$0</div>
          <div className="text-slate-500 mb-6">forever</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 1 headshot per day</li><li>✓ Background removal</li>
            <li>✓ 5 solid color backgrounds</li><li>✓ Standard quality output</li>
          </ul>
          <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">Start Free</a>
        </div>
        <div className="card border-primary relative">
          <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-4 py-1 bg-primary rounded-full text-sm font-bold">BEST VALUE</div>
          <h3 className="text-xl font-bold mb-2">Pro</h3>
          <div className="text-4xl font-bold mb-1">$4.99</div>
          <div className="text-slate-500 mb-6">one-time · 20 credits</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 20 headshots</li><li>✓ AI-generated backgrounds</li>
            <li>✓ All professional styles</li><li>✓ HD quality output</li>
            <li>✓ Commercial use allowed</li>
          </ul>
          <a href="/app" className="block text-center btn-primary">Get Pro →</a>
        </div>
        <div className="card">
          <h3 className="text-xl font-bold mb-2">Business</h3>
          <div className="text-4xl font-bold mb-1">$14.99</div>
          <div className="text-slate-500 mb-6">one-time · 100 credits</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 100 headshots</li><li>✓ Everything in Pro</li>
            <li>✓ Team use</li><li>✓ Priority processing</li>
          </ul>
          <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">Get Business</a>
        </div>
      </div>
    </div>
  )
}
EOF

# === app/api/remove-bg/route.js ===
cat > app/api/remove-bg/route.js << 'EOF'
export async function POST(request) {
  try {
    const { image } = await request.json()
    if (!image) return Response.json({ error: 'No image provided' }, { status: 400 })

    const base64Data = image.split(',')[1]
    const imageBuffer = Buffer.from(base64Data, 'base64')
    const apiKey = process.env.HUGGINGFACE_API_KEY

    if (!apiKey) return Response.json({ error: 'Server not configured' }, { status: 500 })

    const response = await fetch('https://api-inference.huggingface.co/models/briaai/RMBG-2.0', {
      method: 'POST',
      headers: { 'Authorization': `Bearer ${apiKey}`, 'Content-Type': 'application/octet-stream' },
      body: imageBuffer,
    })

    if (!response.ok) {
      if (response.status === 503) return Response.json({ error: 'AI model is loading. Wait 20 seconds and try again.' }, { status: 503 })
      return Response.json({ error: 'Failed to process image' }, { status: 500 })
    }

    const resultBuffer = await response.arrayBuffer()
    const resultBase64 = Buffer.from(resultBuffer).toString('base64')
    return Response.json({ processedImage: `data:image/png;base64,${resultBase64}` })
  } catch (error) {
    return Response.json({ error: 'An unexpected error occurred' }, { status: 500 })
  }
}
EOF

# === app/api/generate-bg/route.js ===
cat > app/api/generate-bg/route.js << 'EOF'
export async function POST(request) {
  try {
    const { prompt, width = 1024, height = 1024 } = await request.json()
    if (!prompt) return Response.json({ error: 'No prompt provided' }, { status: 400 })

    const enhancedPrompt = `professional headshot background, ${prompt}, high quality, photography, 8k`
    const encodedPrompt = encodeURIComponent(enhancedPrompt)
    const imageUrl = `https://image.pollinations.ai/prompt/${encodedPrompt}?width=${width}&height=${height}&nologo=true`

    const response = await fetch(imageUrl)
    if (!response.ok) return Response.json({ error: 'Failed to generate background' }, { status: 500 })

    const buffer = await response.arrayBuffer()
    const base64 = Buffer.from(buffer).toString('base64')
    return Response.json({ backgroundImage: `data:image/jpeg;base64,${base64}` })
  } catch (error) {
    return Response.json({ error: 'Failed to generate background' }, { status: 500 })
  }
}
EOF

echo ""
echo "✅ 所有文件创建完成！"
echo ""
echo "📂 文件列表："
find . -type f -not -path './.git/*' | sort
echo ""
echo "🚀 接下来运行："
echo "   npm install"
echo "   npm run dev"
