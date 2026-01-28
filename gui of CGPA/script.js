// Core variables mirroring the Python implementation
let totalPoints = 0;
let totalCredits = 0;
let courseCount = 0;
let maxCourses = 0;
let courses = [];

// DOM Elements
const setupSection = document.getElementById('setup-section');
const inputSection = document.getElementById('input-section');
const resultsSection = document.getElementById('results-section');

const maxCoursesInput = document.getElementById('max-courses');
const btnSetCourses = document.getElementById('btn-set-courses');

const courseNameInput = document.getElementById('course-name');
const creditHoursInput = document.getElementById('credit-hours');
const marksInput = document.getElementById('marks');
const btnAddCourse = document.getElementById('btn-add-course');
const btnReset = document.getElementById('btn-reset');

const progressFill = document.getElementById('progress-fill');
const courseCountDisplay = document.getElementById('course-count');
const maxCoursesDisplay = document.getElementById('max-courses-display');
const gpaDisplay = document.getElementById('gpa-value');
const courseList = document.getElementById('course-list');

// Logic for calculating GP from marks
function calculateGp(marks) {
    if (marks >= 85) return 4.0;
    if (marks >= 80) return 3.7;
    if (marks >= 75) return 3.3;
    if (marks >= 70) return 3.0;
    if (marks >= 65) return 2.7;
    if (marks >= 60) return 2.3;
    if (marks >= 55) return 2.0;
    if (marks >= 50) return 1.7;
    return 0.0;
}

// Helper to show messages (could be replaced with a nicer toast, but alert is functional for now 
// or I can implement a quick bespoke notification if requested, but let's stick to simple validation alerts first)
function showAlert(message) {
    alert(message);
}

// Setup Phase
btnSetCourses.addEventListener('click', () => {
    const val = parseInt(maxCoursesInput.value);
    if (!val || val <= 0) {
        showAlert("Please enter a valid number of courses.");
        return;
    }
    
    maxCourses = val;
    maxCoursesDisplay.textContent = maxCourses;
    
    // Transition
    setupSection.classList.add('hidden');
    inputSection.classList.remove('hidden');
    inputSection.classList.add('fade-in');
});

// Add Course
btnAddCourse.addEventListener('click', () => {
    if (courseCount >= maxCourses) {
        showAlert("All courses added! Proceeding to results.");
        return;
    }

    const name = courseNameInput.value || `Course ${courseCount + 1}`;
    const credit = parseFloat(creditHoursInput.value);
    const marks = parseFloat(marksInput.value);

    // Validation
    if (isNaN(credit) || credit <= 0) {
        showAlert("Please enter valid credit hours.");
        return;
    }
    if (isNaN(marks) || marks < 0 || marks > 100) {
        showAlert("Please enter valid marks (0-100).");
        return;
    }

    // Calculation
    const gp = calculateGp(marks);
    
    totalPoints += gp * credit;
    totalCredits += credit;
    courseCount++;

    // Update State
    courses.push({ name, credit, marks, gp });
    
    // Update UI
    courseNameInput.value = '';
    creditHoursInput.value = '';
    marksInput.value = '';
    courseNameInput.focus();

    updateProgress();
    addCourseToList(name, credit, marks, gp);

    // Check completion
    if (courseCount >= maxCourses) {
        setTimeout(() => {
            showResults();
        }, 500);
    }
});

function updateProgress() {
    courseCountDisplay.textContent = courseCount;
    const percentage = (courseCount / maxCourses) * 100;
    progressFill.style.width = `${percentage}%`;
}

function addCourseToList(name, credit, marks, gp) {
    const li = document.createElement('li');
    li.className = 'course-item';
    li.innerHTML = `
        <div class="course-info">
            <span class="course-title">${name}</span>
            <span class="course-details">${credit} Credits • ${marks} Marks</span>
        </div>
        <span class="course-grade">${gp.toFixed(1)} GP</span>
    `;
    courseList.appendChild(li);
}

function showResults() {
    inputSection.classList.add('hidden');
    resultsSection.classList.remove('hidden');
    resultsSection.classList.add('fade-in');

    const gpa = totalCredits === 0 ? 0 : (totalPoints / totalCredits);
    gpaDisplay.textContent = gpa.toFixed(2);
}

// Reset
btnReset.addEventListener('click', () => {
    totalPoints = 0;
    totalCredits = 0;
    courseCount = 0;
    maxCourses = 0;
    courses = [];

    // Clear UI
    courseList.innerHTML = '';
    maxCoursesInput.value = '';
    courseNameInput.value = '';
    creditHoursInput.value = '';
    marksInput.value = '';
    progressFill.style.width = '0%';
    courseCountDisplay.textContent = '0';
    
    resultsSection.classList.add('hidden');
    setupSection.classList.remove('hidden');
    setupSection.classList.add('fade-in');
});
