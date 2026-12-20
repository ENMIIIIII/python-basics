def letter_grade(avg):
    if avg >= 85:
        return "A"
    if avg >= 70:
        return "B"
    if avg >= 40:
        return "C"
    return "F"


def summarize_scores(scores):
    if not scores:
        return None

    total = 0
    highest = scores[0]
    lowest = scores[0]
    passed = 0

    for score in scores:
        total += score
        if score > highest:
            highest = score
        if score < lowest:
            lowest = score
        if score >= 40:
            passed += 1

    average = total / len(scores)
    return {
        "count": len(scores),
        "average": round(average, 2),
        "grade": letter_grade(average),
        "highest": highest,
        "lowest": lowest,
        "passed": passed,
        "failed": len(scores) - passed,
    }


if __name__ == "__main__":
    sample_marks = [78, 92, 35, 64, 88, 51]
    summary = summarize_scores(sample_marks)
    for key, value in summary.items():
        print(f"{key}: {value}")
