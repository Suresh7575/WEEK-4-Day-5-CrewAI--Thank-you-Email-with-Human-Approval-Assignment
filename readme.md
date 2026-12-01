# CrewAI – Thank-You Email with Human Approval

## Project Overview

This project demonstrates how to build an AI-powered Thank-You Email Writer using **CrewAI** and OpenAI.

The AI agent generates a short, professional thank-you email for a client based on the provided details. Before completing the task, the workflow requests human input using CrewAI's `human_input=True` feature.

This creates a Human-in-the-Loop (HITL) workflow where a person can review the generated email, provide feedback, and approve the final content.

## Objectives

- Build an AI agent using CrewAI.
- Generate professional and personalized thank-you emails.
- Integrate OpenAI GPT-4o-mini as the language model.
- Implement human review using `human_input=True`.
- Understand Human-in-the-Loop (HITL) AI workflows.

## Technologies Used

| Technology | Purpose |
|---|---|
| Python 3.12 | Programming language |
| CrewAI | AI agent orchestration |
| OpenAI GPT-4o-mini | Email generation |
| python-dotenv | Secure API key management |
| VS Code / CMD | Development environment |

## Project Structure

```text
WEEK 4 - Day 5 CrewAI Thank-You Email with Human Approval/
│
├── venv312/
│
├── .env
│
├── thank_you_crew.py
│
└── README.md
```

**Note:** The `.env` file contains your private API key and should never be uploaded to GitHub.

## Installation and Setup

### 1. Create a Virtual Environment

```cmd
py -3.12 -m venv venv312
```

### 2. Activate the Environment

```cmd
venv312\Scripts\activate
```

### 3. Install Required Packages

```cmd
pip install crewai
pip install openai python-dotenv
```

### 4. Configure Environment Variables

Create a `.env` file in the project directory.

```env
OPENAI_API_KEY=your_openai_api_key
```

Replace the placeholder with your actual OpenAI API key.

## How the Project Works

The workflow consists of four main stages:

1. **Agent Creation:** A Client Communication Specialist agent is created using CrewAI.
2. **Email Generation:** The agent receives the client name and reason for appreciation and generates a professional thank-you email.
3. **Human Review:** The task uses `human_input=True` to request human feedback on the generated email.
4. **Final Output:** After human review and approval, the final email is returned and displayed in the terminal.

## Key Implementation

The most important part of this assignment is:

```python
email_task = Task(
    description="Write a professional thank-you email to the client.",
    expected_output="A polished thank-you email.",
    agent=email_agent,
    human_input=True
)
```

The `human_input=True` parameter enables human participation during task execution.

## Running the Project

Execute the following command in CMD:

```cmd
python thank_you_crew.py
```

The workflow will:

- Start the CrewAI agent.
- Generate a thank-you email.
- Pause for human review and input.
- Continue after receiving human feedback.
- Display the final email in the terminal.

## Example Input

```python
inputs={
    "client_name": "John Smith",
    "reason": "his time and support during today's business meeting"
}
```

## Expected Email Format

**Subject:** Thank You for Your Time and Support

Dear John,

Thank you for taking the time to meet with us today. I truly appreciate your valuable input and continued support.

It was a pleasure discussing our business opportunities, and I look forward to working together on our future initiatives.

Best regards,  
Your Name

*Example email format for illustration.*

## Key Learnings

Through this assignment, I learned:

- How to create and configure a CrewAI agent.
- How to define tasks and expected outputs.
- How to integrate OpenAI with CrewAI.
- How to manage API keys using environment variables.
- How to implement human approval using `human_input=True`.
- Why human supervision is important in AI-powered communication.

## Conclusion

This assignment demonstrates how AI agents can automate everyday business communication while keeping humans involved in important decisions.

The Human-in-the-Loop approach helps ensure that AI-generated emails are reviewed before being finalized, improving communication quality and reliability.

**Assignment:** WEEK 4 – Day 5  
**Topic:** CrewAI – Thank-You Email with Human Approval  
**Framework:** CrewAI  
**LLM:** OpenAI GPT-4o-mini