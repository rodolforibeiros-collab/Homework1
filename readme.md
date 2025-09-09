# MIT Sloan Fellows MBA - CrewAI Digital Twin Assignment
**Student:** Luiz Rodolfo Ribeiro  
**Course:** Sloan Fellows MBA  
**Assignment:** Design a CrewAI Agent Digital Twin  

## Project Overview
This project creates a digital twin agent that embodies my skills, personality, and professional background as a Brazilian finance professional studying at MIT, with plans to launch a fintech company.

## About Me
- **Name:** Luiz Rodolfo Ribeiro
- **Background:** 40-year-old Brazilian finance professional
- **Family:** Married to Giovanna Gazzoni, father of Andre (10), Gabriel (6), and Rafael (1)
- **Education:** Currently at MIT Sloan Fellows MBA
- **Vision:** Launch a fintech using Agent AI and Open Banking to democratize financial services

## Digital Twin Agent Specifications

### Agent Configuration
- **Role:** Senior Finance & Fintech Innovation Strategist
- **Goal:** Provide strategic insights on finance, fintech, and business development
- **Personality:** Brazilian warmth + Professional expertise + Family values + Innovation focus

### Capabilities
- Self-introduction for professional settings
- Background summarization in concise formats
- Fintech vision articulation
- Financial strategy consultation (conceptual)

## 📁 File Structure
```
MIT-CrewAI-Homework/
├── README.md                 # This file
├── requirements.txt          # Dependencies
├── .env.example              # Environment variables template
├── hw1.py                    # Main CrewAI implementation
```

## 🚀 How to Run

### Option 1: Full CrewAI Agent (requires OpenAI API)
1. Clone this repository
2. Install dependencies: `pip install -r requirements.txt`
3. Copy `.env.example` to `.env` and add your OpenAI API key
4. Run: `python digital_twin_agent.py`

## 📊 Results & Analysis

### What Worked ✅
- Agent successfully embodied personal and professional persona
- Maintained consistent character across multiple task types
- Generated appropriate responses for classroom setting
- Integrated family, professional, and academic context effectively

### What Didn't Work ❌
- API quota limitations during testing phase. I bought more.
- Limited real-time financial data access without specialized tools. This is a next step.
- Generic responses without industry-specific databases. This is a next step.

### Key Learnings 💡
- CrewAI excels at persona-driven agent creation
- Detailed backstory crucial for consistent responses
- Production deployment requires careful API cost management
- Local models viable for development, cloud APIs for production

## 🔧 Technical Implementation

### Dependencies
- crewai==0.28.8
- python-dotenv==1.0.0
- openai==1.3.0

### Environment Setup
```bash
# Install dependencies
pip install -r requirements.txt

# Set up environment variables
cp .env.example .env
# Edit .env with your API keys
```

## 🎓 Academic Reflection
This assignment demonstrated the practical application of AI agents in professional settings. The digital twin concept has significant potential for:
- Personal brand management
- Automated customer service in fintech
- Scalable financial advisory services
- Cross-cultural business communication

## 🚀 Future Enhancements
- Integration with financial APIs (Bloomberg, Yahoo Finance)
- Email drafting capabilities
- Calendar scheduling integration
- Open Banking API connections
- Multi-language support for Latin American markets

## 📞 Contact
- **Student:** Luiz Rodolfo Ribeiro
- **Program:** MIT Sloan Fellows MBA
- **Email:** rodonel@mit.edu

---
*Submitted as homework for MIT AI Studio*