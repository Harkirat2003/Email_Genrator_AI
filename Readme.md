"""GenAI Leave Email Generator (Web Version)

This project is a lightweight, web-based tool that uses the Google Gemini API to generate professional leave request emails automatically. It replaces the previous Streamlit implementation with a standard HTML, CSS, and JavaScript stack for better flexibility and browser-based performance.

🚀 Features
Professional Templates: Automatically drafts well-structured leave requests.

User-Friendly UI: A clean, responsive design featuring a modern gradient background.

Instant Generation: Uses the google-generative-ai SDK to fetch results from Gemini in real-time.

🛠 Prerequisites
To run this application, you will need:

An active Google AI Studio API Key (Get it here).

A local web server (e.g., Python's http.server or a VS Code Live Server extension).

⚙️ Installation & Usage
Clone/Download the repository to your local machine.

Configure the API Key:

Open script.js.

Locate the line: const genAI = new GoogleGenerativeAI("YOUR_API_KEY_HERE");

Replace YOUR_API_KEY_HERE with your actual API key.

Run the Server:

Open your terminal in the project directory.

Run: python -m http.server 8000

Access the App: Open your browser and navigate to http://localhost:8501.

📂 Project Structure:-

index.html: Contains the layout and structure of the application.

style.css: Manages the UI/UX, including the gradient background and responsive containers.

script.js: Handles the logic for collecting user input and communicating with the Gemini API.

app.py: The main entry point for the Streamlit application that handles the UI layout.  

email_generator.py: The logic file containing the generate_leave_email function and the connection to the Google GenAI API.  
"""