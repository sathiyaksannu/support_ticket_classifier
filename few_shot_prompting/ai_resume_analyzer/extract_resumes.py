import os
import json
from openai import OpenAI

# Create OpenAI client
client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

# Read system prompt
with open("extraction_prompt_schema/system_prompt_v1.txt", "r") as file:
    system_prompt = file.read()

# Read all resume files
for i in range(1, 9):

    file_name = f"resumes/resume_{i:02d}.txt"

    with open(file_name, "r") as file:
        resume_text = file.read()

    # Send resume to OpenAI
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        temperature=0,
        response_format={"type": "json_object"},
        messages=[
            {"role": "system", "content": system_prompt},
            {"role": "user", "content": resume_text}
        ]
    )

    # Get JSON output
    result = response.choices[0].message.content

    # Save output
    output_file = f"extraction_prompt_schema/output_{i:02d}.json"

    with open(output_file, "w") as file:
        json.dump(json.loads(result), file, indent=4)

    print(f"Resume {i} extracted successfully")

print("All 8 resumes completed!")