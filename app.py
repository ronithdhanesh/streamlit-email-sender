from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import JsonOutputParser
from langchain_groq import ChatGroq
import os
import streamlit as st # Import streamlit to access the secrets manager

# We no longer need to load_dotenv as Streamlit will handle the secrets
# from dotenv import load_dotenv
# load_dotenv()

def retrieve_items(query):
    """
    Analyzes a user query and uses an LLM to generate email details
    in a JSON format.

    Args:
        query (str): The user's request for an email.

    Returns:
        tuple: A tuple containing the receiver, subject, and body of the email.
    """
    # Get the API key securely from Streamlit's secrets manager
    # This environment variable will now be available for ChatGroq
    os.environ["GROQ_API_KEY"] = st.secrets["GROQ_API_KEY"]

    # Initialize the LLM. It will now automatically pick up the API key
    # from the environment variable we just set.
    llm = ChatGroq(model="llama3-70b-8192")

    prompt = ChatPromptTemplate([
        ("system", """ you are an output parser that will be in chatbot , the person is going to give you instructions to send a mail
        to a persons email address regarding something, analyze the query and give the output in a JSON format in the suitable way
        your output should contain
        1 - receiver
        2 - subject
        3 - body
        analyze the query and if theres no proper subject given , create a suitable one
        if the body of the query is not proper , make it into a good way as well
        NO OTHER PREAMBLE AND MARKDOWN , JUST THE JSON OUTPUT SHOULD BE GIVEN """),
        ("human", "{query}")
    ])

    parser = JsonOutputParser()
    chain = prompt | llm | parser

    res = chain.invoke({"query": query})

    receiver = res["receiver"]
    subject = res["subject"]
    body = res["body"]

    return receiver, subject, body

