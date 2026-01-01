def generate_advice(data, results):
    advice = []

    if data["market_price"] > results["prices"]["safe"]:
        advice.append("📈 السوق مرتفع – خزّن جزء من المخزون")
    else:
        advice.append("📉 السوق منخفض – بيع سريع وتقليل التخزين")

    if data["waste_percent"] > 3:
        advice.append("⚠️ الفاقد عالي – راجع التخزين والتعامل")

    advice.append("💡 اقترح تقسيم البيع: جملة سريعة + تجزئة مربحة")

    return advice
