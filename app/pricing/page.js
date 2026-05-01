export default function PricingPage() {
  return (
    <div className="max-w-6xl mx-auto px-6 py-20">
      <h1 className="text-4xl font-bold text-center mb-4">
        Simple, <span className="gradient-text">Fair</span> Pricing
      </h1>
      <p className="text-center text-slate-400 mb-12 max-w-xl mx-auto">
        Start free. Pay only when you need more. No subscriptions, no tricks.
      </p>

      <div className="grid md:grid-cols-3 gap-8 max-w-4xl mx-auto">
        {/* Free */}
        <div className="card">
          <h3 className="text-xl font-bold mb-2">Free</h3>
          <div className="text-4xl font-bold mb-1">$0</div>
          <div className="text-slate-500 mb-6">forever</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 1 headshot per day</li>
            <li>✓ Background removal</li>
            <li>✓ 5 solid color backgrounds</li>
            <li>✓ Standard quality output</li>
            <li>✓ Personal use</li>
          </ul>
          <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">
            Start Free
          </a>
        </div>

        {/* Pro */}
        <div className="card border-primary relative">
          <div className="absolute -top-3 left-1/2 -translate-x-1/2 px-4 py-1 bg-primary rounded-full text-sm font-bold">
            BEST VALUE
          </div>
          <h3 className="text-xl font-bold mb-2">Pro</h3>
          <div className="text-4xl font-bold mb-1">$4.99</div>
          <div className="text-slate-500 mb-6">one-time · 20 credits</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 20 headshots</li>
            <li>✓ AI-generated backgrounds</li>
            <li>✓ 4 gradient backgrounds</li>
            <li>✓ HD quality output</li>
            <li>✓ Commercial use allowed</li>
            <li>✓ No watermark</li>
          </ul>
          <a href="/app" className="block text-center btn-primary">
            Get Pro →
          </a>
        </div>

        {/* Business */}
        <div className="card">
          <h3 className="text-xl font-bold mb-2">Business</h3>
          <div className="text-4xl font-bold mb-1">$14.99</div>
          <div className="text-slate-500 mb-6">one-time · 100 credits</div>
          <ul className="space-y-3 text-slate-400 mb-8">
            <li>✓ 100 headshots</li>
            <li>✓ Everything in Pro</li>
            <li>✓ Team use</li>
            <li>✓ Priority processing</li>
            <li>✓ Full commercial license</li>
          </ul>
          <a href="/app" className="block text-center py-3 border border-slate-600 rounded-xl hover:border-primary transition">
            Get Business
          </a>
        </div>
      </div>

      {/* FAQ */}
      <div className="max-w-2xl mx-auto mt-20">
        <h2 className="text-2xl font-bold text-center mb-8">FAQ</h2>
        <div className="space-y-6">
          <div className="card">
            <h3 className="font-bold mb-2">How does it work?</h3>
            <p className="text-slate-400">Upload a selfie → AI removes the background → Choose a professional background → Download your headshot. The whole process takes about 30 seconds.</p>
          </div>
          <div className="card">
            <h3 className="font-bold mb-2">Are my photos stored?</h3>
            <p className="text-slate-400">No. Your photos are processed in real-time and immediately deleted. We never store any images on our servers.</p>
          </div>
          <div className="card">
            <h3 className="font-bold mb-2">Can I use it for LinkedIn?</h3>
            <p className="text-slate-400">Absolutely! Our headshots are perfect for LinkedIn, resumes, company websites, social media profiles, and more.</p>
          </div>
          <div className="card">
            <h3 className="font-bold mb-2">What if I'm not happy with the result?</h3>
            <p className="text-slate-400">Try different backgrounds and styles. Free users get 1 attempt per day, Pro users get 20 attempts. If you're still not satisfied, contact us for a refund.</p>
          </div>
        </div>
      </div>
    </div>
  )
}
