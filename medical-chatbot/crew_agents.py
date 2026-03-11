from crewai import Agent, Task, Crew, Process
from utils_simple import get_groq_model

def run_medical_crew(image_analysis_text: str, user_question: str) -> str:
    """
    Sets up a crew of medical AI agents to discuss the image analysis results and answer the user question.
    """
    # Use LLaMA 3.3 model from Groq
    llm = get_groq_model()
    # CrewAI requires a specific LLM format when passing from LangChain or setting directly by string
    llm_string = "groq/llama-3.3-70b-versatile"
    
    specialist = Agent(
        role='Medical Diagnostician',
        goal='Analyze the provided visual findings and patient query to identify potential conditions or implications.',
        backstory='You are a top-tier medical diagnostician and specialist known for brilliant diagnostic skills and deep understanding of human pathology.',
        allow_delegation=False,
        verbose=True,
        llm=llm_string
    )
    
    physician = Agent(
        role='General Physician',
        goal='Review the diagnostician assessment and create a compassionate, easy-to-understand summary and action plan for the patient.',
        backstory='You are an empathetic, highly experienced family doctor who is great at breaking down complex medical jargon for patients. You always remind patients to consult real human doctors.',
        allow_delegation=False,
        verbose=True,
        llm=llm_string
    )

    task1 = Task(
        description=f"Initial Visual AI Analysis of Patient Report: '{image_analysis_text}'\n\nPatient's Question: '{user_question}'\n\nAnalyze these findings and provide a comprehensive specialist evaluation of the condition.",
        expected_output="A detailed specialist medical assessment based on the provided findings.",
        agent=specialist
    )
    
    task2 = Task(
        description="Take the diagnostician's evaluation and translate it into a friendly, plain-English explanation for the patient. Address the Patient's Question directly, and crucially, provide concrete suggestions for lifestyle improvements (e.g., diet, exercise, habits) to help manage or improve their conditions. Ensure to include a standard medical disclaimer at the end.",
        expected_output="A clear, patient-friendly response summarizing the medical assessment, actionable lifestyle/habit recommendations, and advising on next steps.",
        agent=physician
    )
    
    crew = Crew(
        agents=[specialist, physician],
        tasks=[task1, task2],
        verbose=True,
        process=Process.sequential
    )
    
    result = crew.kickoff()
    return str(result)
