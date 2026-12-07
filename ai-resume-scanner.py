# Day 1 - Session 2: AI Resume Reviewer
from langchain_ollama import ChatOllama
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser

# 1. Initialize the model
llm = ChatOllama(model="llama3.2", temperature=0.3)

# 2. Create the prompt template
prompt = ChatPromptTemplate.from_messages([
    ("system", """You are an expert HR recruiter and career coach 
    with 10+ years of experience. Analyze the given resume and provide 
    structured, honest, and actionable feedback."""),
    ("human", """
    Please review this resume and provide:
    
    **SCORE:** Give an overall score out of 10
    
    **STRENGTHS** (top 3):
    - Point 1
    - Point 2  
    - Point 3
    
    **AREAS TO IMPROVE** (top 3):
    - Point 1
    - Point 2
    - Point 3
    
    **ACTION ITEMS** (specific suggestions):
    - Suggestion 1
    - Suggestion 2
    - Suggestion 3
    
    **INTERVIEW READINESS:** One sentence summary
    
    Resume:
    {resume}
    """)
])

# 3. Build the chain using LCEL (pipe syntax)
parser = StrOutputParser()
chain = prompt | llm | parser

# 4. Sample resume to test with
sample_resume = """
Name: Rahul Kumar
Email: rahul@email.com | LinkedIn: linkedin.com/in/rahulkumar

EDUCATION
B.E. Computer Science | Jyothy Institute of Technology | 2022-2026
CGPA: 7.8/10

SKILLS
Programming: Python, Java, C++
Web: HTML, CSS, JavaScript (basic)
Tools: Git, VS Code

PROJECTS
Library Management System - Built using Python and MySQL
Simple Calculator App - Android app using Java

INTERNSHIP
Web Development Intern | ABC Company | June 2024 (1 month)
- Worked on HTML/CSS pages
- Attended team meetings

ACHIEVEMENTS
- Participated in college hackathon
- Member of coding club
"""

# 5. Run the chain
print("Analyzing resume... Please wait\n")
result = chain.invoke({"resume": sample_resume})
print(result)
print("\n" + "="*50)
print("Review complete! Replace sample_resume with your own.")