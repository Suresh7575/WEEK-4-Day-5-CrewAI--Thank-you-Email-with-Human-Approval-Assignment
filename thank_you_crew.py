
import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew, Process, LLM

# Load API key from .env
load_dotenv(override=True)

# Configure OpenAI LLM
llm = LLM(
    model="openai/gpt-4o-mini",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.7
)

# Create the Thank-you Email Agent
email_agent = Agent(
    role="Client Communication Specialist",
    goal="Write professional, warm, and concise thank-you emails to clients",
    backstory=(
        "You are an experienced client communication specialist. "
        "You write polite, professional, personalized thank-you emails "
        "that strengthen business relationships."
    ),
    llm=llm,
    verbose=True
)

# Create the Email Writing Task
email_task = Task(
    description=(
        "Write a short, professional thank-you email to {client_name}. "
        "Thank the client for {reason}. "
        "The email should be warm, polite, concise, and business appropriate. "
        "Include a subject line and email body. "
        "Avoid unnecessary details and keep the email under 150 words."
    ),
    expected_output=(
        "A polished thank-you email containing a subject line, "
        "greeting, email body, and professional closing."
    ),
    agent=email_agent,
    human_input=True
)

# Create the Crew
thank_you_crew = Crew(
    agents=[email_agent],
    tasks=[email_task],
    process=Process.sequential,
    verbose=True
)

# Run the Crew
if __name__ == "__main__":
    result = thank_you_crew.kickoff(
        inputs={
            "client_name": "John Smith",
            "reason": "his time and support during today's business meeting"
        }
    )

    print("\n" + "=" * 50)
    print("FINAL THANK-YOU EMAIL")
    print("=" * 50)
    print(result)
