export async function POST(request) {
  try {
    const { prompt, width = 1024, height = 1024 } = await request.json()

    if (!prompt) {
      return Response.json({ error: 'No prompt provided' }, { status: 400 })
    }

    // 使用 Pollinations.ai 生成背景（完全免费，无需API Key）
    const enhancedPrompt = `professional headshot background, ${prompt}, high quality, photography, 8k`
    const encodedPrompt = encodeURIComponent(enhancedPrompt)
    const imageUrl = `https://image.pollinations.ai/prompt/${encodedPrompt}?width=${width}&height=${height}&nologo=true`

    // 获取生成的图片
    const response = await fetch(imageUrl)

    if (!response.ok) {
      return Response.json(
        { error: 'Failed to generate background' },
        { status: 500 }
      )
    }

    const buffer = await response.arrayBuffer()
    const base64 = Buffer.from(buffer).toString('base64')
    const dataUrl = `data:image/jpeg;base64,${base64}`

    return Response.json({ backgroundImage: dataUrl })

  } catch (error) {
    console.error('Background generation error:', error)
    return Response.json(
      { error: 'Failed to generate background' },
      { status: 500 }
    )
  }
}
