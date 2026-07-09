import os
from google import genai


client = genai.Client(api_key="---Enter Your API Key Here---")

def generate_leave_email(employee_name, manager_name, reason, start_date, end_date):
   
    if not employee_name or not manager_name or not reason:
        return " Please fill in all the details (Name, Manager, and Reason) to generate the email."

    
    prompt = f"""
    Write a highly professional leave request email using the following information:
    - Employee Name: {employee_name}
    - Manager Name: {manager_name}
    - Reason for Leave: {reason}
    - Leave Start Date: {start_date}
    - Leave End Date: {end_date}

    Output requirements:
    1. A clear and professional Subject line.
    2. A formal email body explaining the situation politely.
    3. A proper closing / regards section.
    """

    try:
        
        response = client.models.generate_content(
            model='gemini-2.5-flash',
            contents=prompt,
        )
        return response.text
    except Exception as e:
        return f" Error generating email: {str(e)}\n\n(Kindly check if your API key is correct and valid.)"