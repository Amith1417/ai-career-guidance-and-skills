-- Database Schema for AI Career Guidance System

CREATE DATABASE IF NOT EXISTS career_guidance_db;
USE career_guidance_db;

-- Users Table (Authentication)
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password_hash VARCHAR(255) NOT NULL,
    role ENUM('student', 'admin') DEFAULT 'student',
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
);

-- Careers Table
CREATE TABLE IF NOT EXISTS careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(100) NOT NULL,
    description TEXT,
    avg_salary VARCHAR(50),
    demand_level ENUM('High', 'Medium', 'Low') DEFAULT 'Medium'
);

-- Skills Table
CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(50) UNIQUE NOT NULL
);

-- Mapping Skills to Careers (Many-to-Many)
CREATE TABLE IF NOT EXISTS career_skills (
    career_id INT,
    skill_id INT,
    PRIMARY KEY (career_id, skill_id),
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);

-- Student Profiles (Linked to Users)
CREATE TABLE IF NOT EXISTS student_profiles (
    user_id INT PRIMARY KEY,
    academic_level VARCHAR(50), -- e.g., 10th, 12th, Bachelors, Masters
    gpa_or_percentage FLOAT,
    interests TEXT, -- Comma separated or JSON
    aptitude_score FLOAT, 
    resume_path VARCHAR(255),
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- Student Skills (What they already know)
CREATE TABLE IF NOT EXISTS student_skills (
    student_id INT,
    skill_id INT,
    proficiency ENUM('Beginner', 'Intermediate', 'Advanced'),
    PRIMARY KEY (student_id, skill_id),
    FOREIGN KEY (student_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);

-- Recommended Courses/Resources for Skills
CREATE TABLE IF NOT EXISTS courses (
    id INT AUTO_INCREMENT PRIMARY KEY,
    title VARCHAR(200) NOT NULL,
    provider VARCHAR(100), -- e.g., Coursera, Udemy
    link VARCHAR(255),
    skill_id INT,
    difficulty ENUM('Beginner', 'Intermediate', 'Advanced'),
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);
