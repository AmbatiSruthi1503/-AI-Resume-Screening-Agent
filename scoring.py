def candidate_status(score):

    if score >= 70:
        return "✅ Shortlisted"

    elif score >= 50:
        return "🟡 Consider"

    else:
        return "❌ Rejected"