export default function Home() {
  return (
    <div>
      {/* ========== HERO ========== */}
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
          <a href="/app" className="btn-primary text-lg">
            Create My Headshot Free →
          </a>
        </div>

        {/* Before/After 展示 */}
        <div className="mt-16 max-w-4xl mx-auto">
          <div className="grid md:grid-cols-2 gap-8">
            <div className="card text-center">
              <div className="text-sm text-slate-500 mb-3">📱 BEFORE</div>
              <div className="w-48 h-48 mx-auto rounded-2xl bg-slate-700 flex items-center justify-center text-6xl">
                🤳
              </div>
              <p className="mt-4 text-slate-400">Your everyday selfie</p>
            </div>
            <div className="card text-center border-primary/50">
              <div className="text-sm text-primary mb-3">✨ AFTER</div>
              <div className="w-48 h-48 mx-auto rounded-2xl bg-gradient-to-br from-primary/20 to-purple-500/20 flex items-center justify-center text-6xl">
                👔
              </div>
              <p className="mt-4 text-white font-medium">Professional headshot</p>
            </div>
          </div>
        </div>
      </section>

      {/* ========== 为什么选择我们 ========== */}
      <section className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">
          Why <span className="gradient-text">HeadshotAI</span>?
        </h2>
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

      {/* ========== 使用步骤 ========== */}
      <section className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">
          Three Steps. That's It.
        </h2>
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
          <a href="/app" className="btn-primary">
            Try It Now — It's Free →
          </a>
        </div>
      </section>

      {/* ========== 价格 ========== */}
      <section id="pricing" className="max-w-6xl mx-auto px-6 py-20">
        <h2 className="text-3xl font-bold text-center mb-12">
          Simple Pricing
        </h2>
        <div className="grid md:grid-cols-2 gap-8 max-w-3xl mx-auto">
          {/* 免费版 */}
          <div className="card">
            <h3 className="text-xl font-bold mb-2">Free</h3>
            <div className="text-4xl font-bold mb-4">$0</div>
            <ul className="space-y-3 text-slate-400 mb-8">
              <li>✓ 1 headshot per day</li>
              <li>✓ Background removal</li>
              <li>✓ Solid color backgrounds</li>
              <li>✓ Standard quality</li>
            </ul>
            <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">
              Get Started Free
            </a>
          </div>

          {/* 付费版 */}
          <div className="card border-primary relative">
            <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-4 py-1 bg-primary rounded-full text-sm font-bold">
              POPULAR
            </div>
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
            <a href="/app" className="block text-center btn-primary">
              Get Pro →
            </a>
          </div>
        </div>
      </section>

      {/* ========== CTA ========== */}
      <section className="max-w-6xl mx-auto px-6 py-20 text-center">
        <div className="card max-w-3xl mx-auto bg-gradient-to-br from-primary/10 to-purple-500/10 border-primary/30">
          <h2 className="text-3xl font-bold mb-4">
            Ready for Your Professional Headshot?
          </h2>
          <p className="text-slate-400 mb-8">
            Join thousands of professionals who upgraded their image with AI.
          </p>
          <a href="/app" className="btn-primary text-lg">
            Create My Headshot — Free →
          </a>
        </div>
      </section>
    </div>
  )
}
