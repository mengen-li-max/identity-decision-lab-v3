def analyze_identity(text):
    if "喜欢" in text or "主动" in text:
        identity = "热爱驱动"
    elif "同学" in text or "老师" in text:
        identity = "归属驱动"
    elif "不敢" in text or "害怕" in text:
        identity = "恐惧驱动"
    else:
        identity = "混合型"

    return {
        "身份类型": identity,
        "建议": "先观察孩子行为变化，不要立刻干预"
    }
