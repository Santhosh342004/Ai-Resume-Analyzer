
/* ==========================================
   RESUMEAI - JAVASCRIPT
   Frontend: HTML, CSS, JavaScript
   Backend: FastAPI
========================================== */

// API CONFIGURATION
const API_BASE_URL = "http://127.0.0.1:8000";


// ==========================================
// 1. HTML ELEMENT REFERENCES
// ==========================================

const resumeForm = document.getElementById("resumeForm");
const resumeFile = document.getElementById("resumeFile");
const resumeFileName = document.getElementById("resumeFileName");
const resumeStatus = document.getElementById("resumeStatus");
const resumeResult = document.getElementById("resumeResult");

const jobForm = document.getElementById("jobForm");
const jobResume = document.getElementById("jobResume");
const jobDescription = document.getElementById("jobDescription");
const jobStatus = document.getElementById("jobStatus");

const matchResult = document.getElementById("matchResult");
const resultsSection = document.getElementById("results-section");

const resumeCountElement = document.getElementById("resumeCount");
const matchCountElement = document.getElementById("matchCount");
const latestScoreElement = document.getElementById("latestScore");


// ==========================================
// 2. APPLICATION STATISTICS
// ==========================================

let resumeCount = 0;
let matchCount = 0;

function updateStatistics(score = null) {

    resumeCountElement.textContent = resumeCount;
    matchCountElement.textContent = matchCount;

    if (score !== null && score !== undefined) {
        latestScoreElement.textContent = score + "%";
    }
}


// ==========================================
// 3. STATUS MESSAGE
// ==========================================

function showStatus(element, message, type) {

    element.textContent = message;
    element.className = "status-message";

    if (type) {
        element.classList.add(type);
    }
}


// ==========================================
// 4. PDF VALIDATION
// ==========================================

function validatePDF(file) {

    if (!file) {
        alert("Please select a PDF resume.");
        return false;
    }

    if (!file.name.toLowerCase().endsWith(".pdf")) {
        alert("Please upload a PDF file only.");
        return false;
    }

    if (file.size > 5 * 1024 * 1024) {
        alert("File size must be below 5 MB.");
        return false;
    }

    return true;
}


// ==========================================
// 5. BACKEND CONNECTION
// ==========================================

async function checkBackendConnection() {

    try {

        const response = await fetch(
            `${API_BASE_URL}/health`
        );

        if (!response.ok) {
            throw new Error("Backend health check failed.");
        }

        const data = await response.json();

        console.log("Backend Connected:", data);

        return true;

    } catch (error) {

        console.error("Backend Connection Failed:", error);

        return false;
    }
}


// ==========================================
// 6. API RESPONSE HANDLING
// ==========================================

async function handleAPIResponse(response) {

    const responseText = await response.text();

    let data;

    try {
        data = JSON.parse(responseText);
    } catch {
        throw new Error("Invalid response received from backend.");
    }

    if (!response.ok) {

        const detail = data.detail;

        throw new Error(
            typeof detail === "string"
                ? detail
                : detail
                    ? JSON.stringify(detail)
                    : "API request failed."
        );
    }

    return data;
}


// ==========================================
// 7. RESUME FILE SELECTION
// ==========================================

resumeFile.addEventListener("change", function () {

    const file = this.files[0];

    if (file) {

        resumeFileName.textContent =
            "✓ Selected: " + file.name;

    } else {

        resumeFileName.textContent = "";

    }
});


// ==========================================
// 8. DRAG AND DROP UPLOAD
// ==========================================

const uploadArea = document.querySelector(".upload-area");

if (uploadArea) {

    ["dragenter", "dragover"].forEach(eventName => {

        uploadArea.addEventListener(eventName, function (event) {

            event.preventDefault();

            uploadArea.classList.add("drag-over");

        });

    });

    ["dragleave", "drop"].forEach(eventName => {

        uploadArea.addEventListener(eventName, function (event) {

            event.preventDefault();

            uploadArea.classList.remove("drag-over");

        });

    });

    uploadArea.addEventListener("drop", function (event) {

        const file = event.dataTransfer.files[0];

        if (!file || !validatePDF(file)) {
            return;
        }

        const transfer = new DataTransfer();

        transfer.items.add(file);

        resumeFile.files = transfer.files;

        resumeFileName.textContent =
            "✓ Selected: " + file.name;

    });
}


// ==========================================
// 9. RESUME ANALYZER
// ==========================================

resumeForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const file = resumeFile.files[0];

    if (!validatePDF(file)) {
        return;
    }

    const formData = new FormData();

    formData.append("file", file);

    const button = resumeForm.querySelector(
        'button[type="submit"]'
    );

    button.disabled = true;
    button.textContent = "Analyzing Resume...";

    resumeResult.classList.add("hidden");

    showStatus(
        resumeStatus,
        "AI is analyzing your resume. Please wait...",
        "loading"
    );

    try {

        console.log("Sending resume to FastAPI...");

        const response = await fetch(
            `${API_BASE_URL}/api/upload-resume`,
            {
                method: "POST",
                body: formData
            }
        );

        const data = await handleAPIResponse(response);

        console.log("Resume API Response:", data);

        if (!data.ai_analysis) {
            throw new Error(
                "Backend did not return the AI analysis."
            );
        }

        resumeCount++;

        updateStatistics();

        showStatus(
            resumeStatus,
            "Resume analyzed and saved successfully!",
            "success"
        );

        resumeResult.textContent =
            "RESUME ANALYSIS REPORT\n\n" +
            "Resume ID: " + data.resume_id + "\n\n" +
            "Filename: " + data.filename + "\n\n" +
            "AI ANALYSIS:\n\n" +
            data.ai_analysis;

        resumeResult.classList.remove("hidden");

        resumeResult.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (error) {

        console.error("Resume Analyzer Error:", error);

        showStatus(
            resumeStatus,
            "Error: " + error.message,
            "error"
        );

    } finally {

        button.disabled = false;
        button.textContent = "Analyze Resume →";

    }

});


// ==========================================
// 10. JOB DESCRIPTION MATCHER
// ==========================================

jobForm.addEventListener("submit", async function (event) {

    event.preventDefault();

    const file = jobResume.files[0];

    const jd = jobDescription.value.trim();

    if (!validatePDF(file)) {
        return;
    }

    if (!jd) {

        alert("Please enter a job description.");

        return;
    }

    const formData = new FormData();

    formData.append("file", file);
    formData.append("job_description", jd);

    const button = jobForm.querySelector(
        'button[type="submit"]'
    );

    button.disabled = true;
    button.textContent = "Matching Resume...";

    resultsSection.classList.add("hidden");

    showStatus(
        jobStatus,
        "AI is comparing your resume with the job description...",
        "loading"
    );

    try {

        console.log("Sending job matching request...");

        const response = await fetch(
            `${API_BASE_URL}/api/match-job`,
            {
                method: "POST",
                body: formData
            }
        );

        const data = await handleAPIResponse(response);

        console.log("Job Matching API Response:", data);

        if (!data.job_match_analysis) {
            throw new Error(
                "Backend did not return the job match analysis."
            );
        }

        matchCount++;

        updateStatistics(data.match_score);

        showStatus(
            jobStatus,
            "Job matching completed and saved successfully!",
            "success"
        );

        matchResult.textContent =
            "JOB MATCH ANALYSIS REPORT\n\n" +
            "Resume ID: " + data.resume_id + "\n\n" +
            "Job Match ID: " + data.job_match_id + "\n\n" +
            "Filename: " + data.filename + "\n\n" +
            "MATCH SCORE: " +
            (
                data.match_score !== null &&
                data.match_score !== undefined
                    ? data.match_score + "/100"
                    : "Not detected"
            ) +
            "\n\n" +
            "AI JOB MATCH ANALYSIS:\n\n" +
            data.job_match_analysis;

        resultsSection.classList.remove("hidden");

        resultsSection.scrollIntoView({
            behavior: "smooth",
            block: "start"
        });

    } catch (error) {

        console.error("Job Matcher Error:", error);

        showStatus(
            jobStatus,
            "Error: " + error.message,
            "error"
        );

    } finally {

        button.disabled = false;
        button.textContent = "Match My Resume →";

    }

});


// ==========================================
// 11. SIDEBAR NAVIGATION
// ==========================================

const navigationLinks = document.querySelectorAll(".nav-link");

navigationLinks.forEach(link => {

    link.addEventListener("click", function () {

        navigationLinks.forEach(item => {
            item.classList.remove("active");
        });

        this.classList.add("active");

    });

});


// ==========================================
// 12. INITIALIZE APPLICATION
// ==========================================

async function initializeApplication() {

    updateStatistics();

    console.log("ResumeAI frontend initialized!");

    const connected = await checkBackendConnection();

    if (connected) {

        console.log("ResumeAI is ready!");

    } else {

        console.warn(
            "Please start your FastAPI backend."
        );

    }
}

initializeApplication();
