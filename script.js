import { GoogleGenerativeAI } from "@google/generative-ai";

const genAI = new GoogleGenerativeAI("Api Key Here");

document.getElementById('generateBtn').addEventListener('click', async () => {
    const emp = document.getElementById('empName').value;
    const mgr = document.getElementById('mgrName').value;
    const res = document.getElementById('reason').value;
    const start = document.getElementById('startDate').value;
    const end = document.getElementById('endDate').value;

    const output = document.getElementById('output');
    output.style.display = "block";
    output.innerText = "Generating...";

    try {
        const model = genAI.getGenerativeModel({ model: "gemini-1.5-flash" });
        const prompt = `Write a professional leave email for ${emp} to ${mgr} regarding ${res} from ${start} to ${end}.`;
        const result = await model.generateContent(prompt);
        output.innerText = result.response.text();
    } catch (error) {
        output.innerText = "Error: " + error.message;
    }
});