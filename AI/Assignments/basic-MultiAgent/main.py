import os
import time
from dotenv import load_dotenv
from google import genai


# Gemini API Configuration
load_dotenv()

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY")
)

MODEL = "gemini-3.5-flash-lite"

def generate_response(prompt):

    for attempt in range(3):
        try:
            response = client.models.generate_content(
                model=MODEL,
                contents=prompt
            )
            return response.text

        except Exception as e:
            if "503" in str(e) or "UNAVAILABLE" in str(e):
                print("Gemini is busy. Retrying...")
                time.sleep(10)
            else:
                raise e

    return "Gemini server is unavailable after 3 attempts."

# Read Python Code
def read_code():

    with open("sample_code.py", "r", encoding="utf-8") as file:
        return file.read()


# Agent 1: Code Analyzer
def code_analyzer(code):

    prompt = f"""
    You are a Code Analyzer Agent.

    Analyze the code and identify:
    1. Purpose of the code
    2. Functions and their responsibilities
    3. Overall code structure

    Code:
    {code}
    """

    return generate_response(prompt)


# Agent 2: Bug Detector
def bug_detector(code):

    prompt = f"""
    You are a Bug Detection Agent.

    Identify:
    1. Logical errors
    2. Runtime errors
    3. Incorrect conditions
    4. Missing input validation

    Explain the issues and suggest corrections.
    Do not invent bugs.

    Code:
    {code}
    """

    return generate_response(prompt)


# Agent 3: Security Reviewer
def security_reviewer(code):

    prompt = f"""
    You are a Security Review Agent.

    Identify:
    1. Hardcoded credentials
    2. Insecure coding practices
    3. Input handling weaknesses
    4. Potential security vulnerabilities

    Explain the risks and suggest secure practices.

    Code:
    {code}
    """
    return generate_response(prompt)


# Agent 4: Code Optimizer
def code_optimizer(code):

    prompt = f"""
    You are a Code Optimization Agent.

    Identify:
    1. Performance improvements
    2. Unnecessary operations
    3. Readability improvements
    4. Better coding practices

    Suggest improvements without changing
    the original code.

    Code:
    {code}
    """

    return generate_response(prompt)


# Agent 5: Final Review Generator
def review_generator(analysis, bugs, security, optimization):

    prompt = f"""
    You are the Final Code Review Agent.

    Prepare a complete code review report.

    CODE ANALYSIS:
    {analysis}

    BUG DETECTION:
    {bugs}

    SECURITY REVIEW:
    {security}

    OPTIMIZATION:
    {optimization}

    Include:
    1. Code Summary
    2. Detected Bugs
    3. Security Issues
    4. Optimization Suggestions
    5. Final Recommendations

    Do not invent findings.
    """

    return generate_response(prompt)


# Main Execution
def run_code_review():

    code = read_code()

    print("\n========== CODE ANALYSIS ==========")
    analysis = code_analyzer(code)
    print(analysis)

    print("\n========== BUG DETECTION ==========")
    bugs = bug_detector(code)
    print(bugs)

    print("\n========== SECURITY REVIEW ==========")
    security = security_reviewer(code)
    print(security)

    print("\n========== CODE OPTIMIZATION ==========")
    optimization = code_optimizer(code)
    print(optimization)

    print("\n========== FINAL CODE REVIEW ==========")
    report = review_generator(
        analysis, bugs, security, optimization
    )

    print(report)

    with open("review_report.txt", "w", encoding="utf-8") as file:
        file.write(report)

    print("\nReport saved successfully!")


if __name__ == "__main__":
    run_code_review()
