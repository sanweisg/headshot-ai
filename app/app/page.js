'use client'

import { useState, useRef, useCallback } from 'react'

// 背景选项配置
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
  const [step, setStep] = useState('upload') // upload | processing | result
  const [originalImage, setOriginalImage] = useState(null)
  const [processedImage, setProcessedImage] = useState(null)
  const [selectedBg, setSelectedBg] = useState({ type: 'solid', id: 'white' })
  const [isDragging, setIsDragging] = useState(false)
  const [error, setError] = useState(null)
  const [usageCount, setUsageCount] = useState(0)
  const fileInputRef = useRef(null)

  // 处理文件上传
  const handleFile = useCallback((file) => {
    if (!file) return
    if (!file.type.startsWith('image/')) {
      setError('Please upload an image file (JPG, PNG)')
      return
    }
    if (file.size > 10 * 1024 * 1024) {
      setError('File too large. Max 10MB.')
      return
    }
    setError(null)
    const reader = new FileReader()
    reader.onload = (e) => {
      setOriginalImage(e.target.result)
      setProcessedImage(null)
      setStep('upload')
    }
    reader.readAsDataURL(file)
  }, [])

  // 拖放处理
  const handleDrop = useCallback((e) => {
    e.preventDefault()
    setIsDragging(false)
    const file = e.dataTransfer.files[0]
    handleFile(file)
  }, [handleFile])

  // 处理头像
  const processHeadshot = async () => {
    if (!originalImage) return

    // 检查免费额度
    const today = new Date().toDateString()
    const stored = JSON.parse(localStorage.getItem('headshot_usage') || '{}')
    const isPro = localStorage.getItem('headshot_pro') === 'true'

    if (!isPro && stored.date === today && stored.count >= 1) {
      setError('Free limit reached (1/day). Upgrade to Pro for unlimited access.')
      return
    }

    setStep('processing')
    setError(null)

    try {
      // 1. 调用API移除背景
      const removeRes = await fetch('/api/remove-bg', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ image: originalImage }),
      })

      if (!removeRes.ok) {
        const errData = await removeRes.json()
        throw new Error(errData.error || 'Failed to process image')
      }

      const { processedImage: cutout } = await removeRes.json()

      // 2. 合成最终图片
      const finalImage = await compositeImage(cutout, selectedBg)
      setProcessedImage(finalImage)
      setStep('result')

      // 更新使用次数
      const newUsage = { date: today, count: (stored.date === today ? stored.count : 0) + 1 }
      localStorage.setItem('headshot_usage', JSON.stringify(newUsage))
      setUsageCount(newUsage.count)

    } catch (err) {
      setError(err.message)
      setStep('upload')
    }
  }

  // 合成图片：背景 + 人像
  const compositeImage = async (cutoutDataUrl, bg) => {
    return new Promise((resolve) => {
      const canvas = document.createElement('canvas')
      const ctx = canvas.getContext('2d')
      const img = new Image()

      img.onload = () => {
        canvas.width = img.width
        canvas.height = img.height

        // 画背景
        if (bg.type === 'solid') {
          const color = BACKGROUNDS.solid.find(b => b.id === bg.id)
          ctx.fillStyle = color?.color || '#ffffff'
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        } else if (bg.type === 'gradient') {
          const grad = BACKGROUNDS.gradient.find(b => b.id === bg.id)
          // 创建渐变
          const gradient = ctx.createLinearGradient(0, 0, canvas.width, canvas.height)
          if (grad?.css.includes('667eea')) {
            gradient.addColorStop(0, '#667eea')
            gradient.addColorStop(1, '#764ba2')
          } else if (grad?.css.includes('2193b0')) {
            gradient.addColorStop(0, '#2193b0')
            gradient.addColorStop(1, '#6dd5ed')
          } else if (grad?.css.includes('f093fb')) {
            gradient.addColorStop(0, '#f093fb')
            gradient.addColorStop(1, '#f5576c')
          } else {
            gradient.addColorStop(0, '#0f2027')
            gradient.addColorStop(0.5, '#203a43')
            gradient.addColorStop(1, '#2c5364')
          }
          ctx.fillStyle = gradient
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        } else if (bg.type === 'ai') {
          // AI背景需要先加载
          ctx.fillStyle = '#f0f0f0'
          ctx.fillRect(0, 0, canvas.width, canvas.height)
        }

        // 画人像（在背景之上）
        ctx.drawImage(img, 0, 0)
        resolve(canvas.toDataURL('image/png'))
      }
      img.src = cutoutDataUrl
    })
  }

  // 下载图片
  const downloadImage = () => {
    if (!processedImage) return
    const link = document.createElement('a')
    link.download = 'headshot.png'
    link.href = processedImage
    link.click()
  }

  return (
    <div className="max-w-6xl mx-auto px-6 py-12">
      <h1 className="text-3xl font-bold text-center mb-8">
        Create Your <span className="gradient-text">Professional Headshot</span>
      </h1>

      {/* 错误提示 */}
      {error && (
        <div className="max-w-2xl mx-auto mb-6 p-4 bg-red-500/10 border border-red-500/30 rounded-xl text-red-400 text-center">
          {error}
        </div>
      )}

      {/* 步骤1：上传 */}
      {step === 'upload' && (
        <div className="max-w-2xl mx-auto">
          {/* 上传区域 */}
          <div
            className={`upload-zone ${isDragging ? 'dragging' : ''}`}
            onDragOver={(e) => { e.preventDefault(); setIsDragging(true) }}
            onDragLeave={() => setIsDragging(false)}
            onDrop={handleDrop}
            onClick={() => fileInputRef.current?.click()}
          >
            {originalImage ? (
              <div>
                <img
                  src={originalImage}
                  alt="Your photo"
                  className="max-h-64 mx-auto rounded-xl mb-4"
                />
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
          <input
            ref={fileInputRef}
            type="file"
            accept="image/*"
            className="hidden"
            onChange={(e) => handleFile(e.target.files[0])}
          />

          {/* 背景选择 */}
          {originalImage && (
            <div className="mt-8">
              <h3 className="text-lg font-bold mb-4">Choose Background</h3>

              {/* 纯色背景 */}
              <div className="mb-4">
                <p className="text-sm text-slate-500 mb-2">Solid Colors</p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.solid.map(bg => (
                    <div
                      key={bg.id}
                      className={`bg-option ${selectedBg.type === 'solid' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      style={{ background: bg.color }}
                      onClick={() => setSelectedBg({ type: 'solid', id: bg.id })}
                      title={bg.label}
                    />
                  ))}
                </div>
              </div>

              {/* 渐变背景 */}
              <div className="mb-4">
                <p className="text-sm text-slate-500 mb-2">Gradients</p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.gradient.map(bg => (
                    <div
                      key={bg.id}
                      className={`bg-option ${selectedBg.type === 'gradient' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      style={{ background: bg.css }}
                      onClick={() => setSelectedBg({ type: 'gradient', id: bg.id })}
                      title={bg.label}
                    />
                  ))}
                </div>
              </div>

              {/* AI背景 */}
              <div className="mb-6">
                <p className="text-sm text-slate-500 mb-2">AI Backgrounds <span className="text-primary text-xs">(Pro)</span></p>
                <div className="flex gap-3 flex-wrap">
                  {BACKGROUNDS.ai.map(bg => (
                    <div
                      key={bg.id}
                      className={`bg-option bg-slate-700 flex items-center justify-center text-xs ${selectedBg.type === 'ai' && selectedBg.id === bg.id ? 'selected' : ''}`}
                      onClick={() => setSelectedBg({ type: 'ai', id: bg.id })}
                      title={bg.label}
                    >
                      {bg.label}
                    </div>
                  ))}
                </div>
              </div>

              {/* 处理按钮 */}
              <button
                className="btn-primary w-full text-center"
                onClick={processHeadshot}
              >
                ✨ Create My Headshot
              </button>
            </div>
          )}
        </div>
      )}

      {/* 步骤2：处理中 */}
      {step === 'processing' && (
        <div className="max-w-2xl mx-auto text-center py-20">
          <div className="spinner mx-auto mb-6"></div>
          <h2 className="text-2xl font-bold mb-2">Creating Your Headshot...</h2>
          <p className="text-slate-400">AI is removing the background and applying your style.</p>
          <p className="text-slate-500 text-sm mt-2">This usually takes 10-30 seconds</p>
        </div>
      )}

      {/* 步骤3：结果 */}
      {step === 'result' && processedImage && (
        <div className="max-w-3xl mx-auto text-center">
          <div className="text-6xl mb-4">🎉</div>
          <h2 className="text-2xl font-bold mb-6">Your Headshot is Ready!</h2>

          <div className="card inline-block p-4 mb-8">
            <img
              src={processedImage}
              alt="Your headshot"
              className="max-h-96 rounded-xl"
            />
          </div>

          <div className="flex justify-center gap-4">
            <button className="btn-primary" onClick={downloadImage}>
              ⬇️ Download Headshot
            </button>
            <button
              className="py-3 px-6 border border-slate-600 rounded-xl hover:border-primary transition"
              onClick={() => { setOriginalImage(null); setProcessedImage(null); setStep('upload') }}
            >
              🔄 Create Another
            </button>
          </div>

          {/* 分享到社交媒体 */}
          <div className="mt-12 card max-w-md mx-auto">
            <p className="text-sm text-slate-400 mb-3">Share your result:</p>
            <div className="flex justify-center gap-4">
              <a
                href={`https://twitter.com/intent/tweet?text=Just%20created%20a%20professional%20headshot%20with%20AI!%20Try%20it%20free%20at%20headshotai.com&url=${encodeURIComponent('https://headshotai.com')}`}
                target="_blank"
                className="px-4 py-2 bg-slate-700 rounded-lg hover:bg-slate-600 transition text-sm"
              >
                Share on X
              </a>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}
