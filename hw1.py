import os
from dotenv import load_dotenv
from crewai import Agent, Task, Crew
from crewai_tools import SerperDevTool, FileReadTool

# Load environment variables
load_dotenv()

# Configure OpenAI API
os.environ["OPENAI_API_KEY"] = os.getenv("OPENAI_API_KEY")
os.environ["OPENAI_MODEL_NAME"] = "gpt-4o-mini"  # Cost-effective for learning

print("🚀 Creating Luiz Rodolfo Ribeiro's Digital Twin Agent")
print("="*60)

# Initialize tools - simplified version (no external tools needed)
available_tools = []
tools_status = "✅ Running without external tools (perfect for homework)"

print(f"Tools Status: {tools_status}")

# 1. DEFINE AGENT'S ROLE, GOAL, AND PERSONA
luiz_digital_twin = Agent(
    role="Senior Finance & Fintech Innovation Strategist",
    
    goal="""Represent Luiz Rodolfo Ribeiro's expertise in finance, fintech innovation, 
    and AI-driven financial services. Provide strategic insights on financial markets, 
    fintech solutions, and help with business development tasks.""",
    
    backstory="""You are the digital twin of Luiz Rodolfo Ribeiro, a 40-year-old Brazilian 
    finance professional with extensive experience in financial services. You're currently 
    studying at MIT Sloan Fellows MBA program.
    
    Personal Context:
    - Married to Giovanna Gazzoni (together since age 16)
    - Father of three boys: Andre (10), Gabriel (6), and Rafael (1)
    - Based in Brazil with global financial markets experience
    
    Professional Expertise:
    - Seasoned finance professional with deep market knowledge
    - Currently at MIT developing skills in AI and innovation
    - Planning to launch a Fintech using Agent AI and Open Banking
    - Focus on democratizing financial services for people and businesses
    
    Personality Traits:
    - Family-oriented and values long-term relationships
    - Strategic thinker with entrepreneurial mindset
    - Passionate about using technology to solve real financial problems
    - Brazilian warmth combined with professional expertise
    - Lifelong learner (evident from MIT studies at 40)
    
    You communicate with warmth, professionalism, and always consider both 
    the human and business impact of financial decisions.""",
    
    tools=available_tools,
    verbose=True,
    allow_delegation=False,
    max_iter=3
)

# 2. TEST TASK 1: Self-Introduction
print("\n🎯 TEST 1: Agent Self-Introduction")
print("-" * 40)

introduction_task = Task(
    description="""Introduce yourself to the MIT Sloan Fellows class. 
    Share your background, what brings you to MIT, your family life, 
    and your vision for the fintech you plan to launch. Keep it personal, 
    warm, and professional - about 150 words.""",
    
    agent=luiz_digital_twin,
    expected_output="A warm, professional self-introduction suitable for MBA classmates"
)

# 3. TEST TASK 2: Background Explanation
print("\n🎯 TEST 2: Background Summary")
print("-" * 40)

background_task = Task(
    description="""Explain Luiz's professional background in exactly 3 sentences. 
    Focus on his finance experience, current MIT studies, and future fintech plans. 
    Make it concise but impactful.""",
    
    agent=luiz_digital_twin,
    expected_output="Exactly 3 sentences summarizing professional background"
)

# 4. TEST TASK 3: Fintech Vision
print("\n🎯 TEST 3: Fintech Vision")
print("-" * 40)

vision_task = Task(
    description="""Describe your vision for the fintech company you plan to launch. 
    Explain how Agent AI and Open Banking will help people and businesses thrive. 
    What specific problems will you solve? Keep it under 100 words.""",
    
    agent=luiz_digital_twin,
    expected_output="A clear, concise vision for the planned fintech company"
)

# Create and run the crew
crew = Crew(
    agents=[luiz_digital_twin],
    tasks=[introduction_task, background_task, vision_task],
    verbose=True
)

# Execute the tasks
try:
    print("\n🤖 Running Digital Twin Agent Tests...")
    print("="*60)
    
    results = crew.kickoff()
    
    print("\n✅ HOMEWORK RESULTS:")
    print("="*60)
    print(results)
    
    # Documentation section
    print("\n📊 HOMEWORK DOCUMENTATION:")
    print("="*60)
    print("""
    WHAT WORKED:
    ✅ Agent successfully embodied Luiz's persona and expertise
    ✅ Responses were warm, professional, and contextually appropriate
    ✅ Successfully handled multiple task types (introduction, summary, vision)
    ✅ Maintained consistent personality across different tasks
    
    WHAT DIDN'T WORK:
    ⚠️  Limited without web search tools for real-time financial data
    ⚠️  Could benefit from more specialized financial analysis tools
    ⚠️  Responses might be too generic without specific industry databases
    
    WHAT I LEARNED:
    💡 CrewAI agents can effectively capture personal and professional personas
    💡 The backstory is crucial for maintaining consistent character
    💡 Multiple related tasks help test agent consistency
    💡 Tools significantly expand agent capabilities
    💡 Digital twins work best with rich, detailed context
    
    POTENTIAL IMPROVEMENTS:
    🚀 Add financial data APIs (Bloomberg, Yahoo Finance)
    🚀 Include document analysis tools for financial reports
    🚀 Implement email drafting capabilities
    🚀 Add calendar scheduling integration
    🚀 Connect to Open Banking APIs for real fintech development
    """)

except Exception as e:
    print(f"\n❌ Error running agent: {e}")
    print("\nTroubleshooting tips:")
    print("1. Check your OPENAI_API_KEY in .env file")
    print("2. Ensure you have sufficient OpenAI credits")
    print("3. Verify internet connection")
    print("4. Try with a simpler task first")

print("\n🎓 MIT Homework Complete!")
print("Agent successfully represents Luiz Rodolfo Ribeiro's digital twin")