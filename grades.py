def average_score(scores:list[int]) -> float:
    return sum(scores) / len(scores)

def pass_fail(score:int) -> str:
    return "pass" if score >= 60 else "fail"

def analyze_scores(scores:list[int]) -> None:
    for score in scores:
        print(f"Score: {score}, Result: {pass_fail(score)}")

if __name__ == "__main__":
    scores = [95, 82, 67, 54, 100, 73]

    print("All scores:", scores)
    print("Class average:", average_score(scores))
    print()

    analyze_scores(scores)
