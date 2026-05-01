export async function POST(request) {
  try {
    const { image } = await request.json()

    if (!image) {
      return Response.json({ error: 'No image provided' }, { status: 400 })
    }

    // 从 data URL 提取 base64 数据
    const base64Data = image.split(',')[1]
    const imageBuffer = Buffer.from(base64Data, 'base64')

    // 调用 Hugging Face RMBG-2.0 模型（免费）
    const apiKey = process.env.HUGGINGFACE_API_KEY

    if (!apiKey) {
      return Response.json(
        { error: 'Server not configured. Please set HUGGINGFACE_API_KEY.' },
        { status: 500 }
      )
    }

    const response = await fetch(
      'https://api-inference.huggingface.co/models/briaai/RMBG-2.0',
      {
        method: 'POST',
        headers: {
          'Authorization': `Bearer ${apiKey}`,
          'Content-Type': 'application/octet-stream',
        },
        body: imageBuffer,
      }
    )

    if (!response.ok) {
      const errorText = await response.text()
      console.error('Hugging Face API error:', errorText)

      // 模型正在加载时返回友好提示
      if (response.status === 503) {
        return Response.json(
          { error: 'AI model is loading. Please wait 20 seconds and try again.' },
          { status: 503 }
        )
      }

      return Response.json(
        { error: 'Failed to process image. Please try again.' },
        { status: 500 }
      )
    }

    // 获取处理后的图片（PNG with transparency）
    const resultBuffer = await response.arrayBuffer()
    const resultBase64 = Buffer.from(resultBuffer).toString('base64')
    const resultDataUrl = `data:image/png;base64,${resultBase64}`

    return Response.json({ processedImage: resultDataUrl })

  } catch (error) {
    console.error('Background removal error:', error)
    return Response.json(
      { error: 'An unexpected error occurred.' },
      { status: 500 }
    )
  }
}
