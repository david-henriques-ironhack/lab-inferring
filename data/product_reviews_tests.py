review_tests = [
    {
        "review": "The GalaxyBuds Pro are comfortable and have excellent sound quality, but the Bluetooth connection drops occasionally so that clearly needs to be improved. The price felt fair, and shipping was fast. Customer support was friendly when I asked about the connection issue.",
        "expected": {
            "sentiment": "positive",
            "is_anger": False,
            "take_action": True
        }
    },
    {
        "review": "I ordered the EcoClean vacuum and it arrived 10 days late. When it did arrive, the packaging was damaged and it didn’t turn on. I contacted customer support but got no helpful response. This has been a frustrating experience.",
        "expected": {
            "sentiment": "negative",
            "is_anger": True,
            "take_action": True
        }
    },
    {
        "review": "The FitTrack scale looks sleek and arrived quickly. Customer support was helpful when I had a setup question. The scale works well, but the app could definitely be improved—it's slow to sync and the interface is confusing. Overall, good product but the app needs a redesign!",
        "expected": {
            "sentiment": "neutral",
            "is_anger": False,
            "take_action": True
        }
    }
]