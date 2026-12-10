from langchain_groq import ChatGroq
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from prompts.interview_prompts import interview_prompts
from prompts.evaluation_prompts import evaluation_prompts
from prompts.next_question_prompts import next_question_prompts
import os
import json 
from dotenv import load_dotenv
load_dotenv()

# load the environments
os.environ['GROQ_API_KEY'] = os.getenv('GROQ_API_KEY')

# model 
model = ChatGroq(model = 'openai/gpt-oss-120b')

# prompt
interview_prompt = ChatPromptTemplate.from_template(interview_prompts)
evaluation_prompt = ChatPromptTemplate.from_template(evaluation_prompts)
next_question_prompt = ChatPromptTemplate.from_template(next_question_prompts)

# output parser 
interview_output_parser = StrOutputParser()
evaluation_output_parser = StrOutputParser()
next_question_output_parser = StrOutputParser()

# create chain 
interview_chain = interview_prompt | model | interview_output_parser
evaluation_chain = evaluation_prompt | model | evaluation_output_parser
next_question_chain = next_question_prompt | model | next_question_output_parser


def generate_interview_question(role, company, interview_type, skills, duration, difficulty):
    try:
        response = interview_chain.invoke({
            "role": role,
            "company": company,
            "interview_type": interview_type,
            "skills": skills,
            "duration": duration,
            "difficulty": difficulty
            }) 
        return response 
    except Exception as e: 
        print(f"Interview Generation Error: {e}")
        return None 

def evaluate_answer(question, answer, role, interview_type):
    try:
        response = evaluation_chain.invoke({""
        "question": question, 
        "answer": answer,
        "role": role, 
        "interview_type": interview_type}) 
    
        return json.loads(response) 
    
    except Exception as e: 
        print(f"Evaluation Error: {e}")
        return None 


def generate_next_question(history):
    try:
        response = next_question_chain.invoke({"history": json.dumps(history, indent=2)}) 
        return response
    except Exception as e: 
        print(f"Next Question Error: {e}")
        return None 
    
    

    





