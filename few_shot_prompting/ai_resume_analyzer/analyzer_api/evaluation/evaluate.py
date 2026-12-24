
import json
from fastapi.testclient import TestClient
from main import app

client = TestClient(app)

# Load golden dataset
with open("evaluation/golden_resumes.json", "r") as file:
    resumes = json.load(file)


def evaluate_resumes():

    all_results = []

    for run in range(2):

        true_positive = 0
        false_positive = 0
        false_negative = 0

        total_score = 0

        print("\nRun:", run + 1)

        for item in resumes:

            expected_skills = item["expected_skills"]

            job_description = (
                "Required skills: " +
                ", ".join(expected_skills)
            )

            response = client.post(
                "/analyze",
                data={
                    "job_description": job_description,
                    "resume_text": item["resume"]
                }
            )

            if response.status_code != 200:
    print("Evaluation stopped.")
    print("Error:", response.json())
    return
            result = response.json()

            extracted_skills = result.get(
                "matched_skills", []
            )

            expected = set(
                skill.lower() for skill in expected_skills
            )

            extracted = set(
                skill.lower() for skill in extracted_skills
            )

            true_positive += len(expected & extracted)

            false_positive += len(extracted - expected)

            false_negative += len(expected - extracted)

            total_score += result.get("score", 0)

            print(
                item["candidate_name"],
                "Expected:", len(expected),
                "Extracted:", len(extracted),
                "Score:", result.get("score", 0)
            )

        if true_positive + false_positive > 0:
            precision = true_positive / (
                true_positive + false_positive
            )
        else:
            precision = 0

        if true_positive + false_negative > 0:
            recall = true_positive / (
                true_positive + false_negative
            )
        else:
            recall = 0

        average_score = total_score / len(resumes)

        all_results.append({
            "precision": precision,
            "recall": recall,
            "average_score": average_score
        })

        print("Precision:", round(precision, 2))
        print("Recall:", round(recall, 2))
        print("Average Score:", round(average_score, 2))

    score_difference = abs(
        all_results[0]["average_score"] -
        all_results[1]["average_score"]
    )

    print("\nFinal Results")
    print("Run 1:", all_results[0])
    print("Run 2:", all_results[1])

    print(
        "Average Score Difference:",
        round(score_difference, 2)
    )


if __name__ == "__main__":
    evaluate_resumes()
