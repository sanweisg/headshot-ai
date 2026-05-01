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
        {/* 顶部导航 */}
        <nav className="fixed top-0 w-full bg-dark/80 backdrop-blur-md z-50 border-b border-slate-800">
          <div className="max-w-6xl mx-auto px-6 py-4 flex items-center justify-between">
            <a href="/" className="text-2xl font-bold gradient-text">HeadshotAI</a>
            <div className="flex items-center gap-6">
              <a href="/#pricing" className="text-slate-300 hover:text-white transition">Pricing</a>
              <a href="/app" className="btn-primary !py-2 !px-5 !text-sm">Try Free →</a>
            </div>
          </div>
        </nav>

        {/* 主内容 */}
        <main className="pt-20">
          {children}
        </main>

        {/* 底部 */}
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
