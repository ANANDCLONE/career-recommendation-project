-- CareerPath Pro - Database Schema
-- Run this file in MySQL to set up the database

CREATE DATABASE IF NOT EXISTS careerpath_db;
USE careerpath_db;

-- =============================================
-- USERS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS users (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    email VARCHAR(150) NOT NULL UNIQUE,
    password_hash VARCHAR(255) NOT NULL,
    stream ENUM('Science', 'Commerce', 'Arts') DEFAULT NULL,
    year ENUM('11th', '12th', 'Graduate') DEFAULT NULL,
    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP
);

-- =============================================
-- APTITUDE QUESTIONS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS aptitude_questions (
    id INT AUTO_INCREMENT PRIMARY KEY,
    stream ENUM('Science', 'Commerce', 'Arts') NOT NULL,
    year ENUM('11th', '12th', 'Graduate') NOT NULL,
    question TEXT NOT NULL,
    option_a VARCHAR(255) NOT NULL,
    option_b VARCHAR(255) NOT NULL,
    option_c VARCHAR(255) NOT NULL,
    option_d VARCHAR(255) NOT NULL,
    correct_option ENUM('A', 'B', 'C', 'D') NOT NULL,
    category VARCHAR(100) NOT NULL COMMENT 'Skill category this question tests',
    difficulty ENUM('Easy', 'Medium', 'Hard') DEFAULT 'Medium'
);

-- =============================================
-- TEST RESULTS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS test_results (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    total_score INT NOT NULL,
    max_score INT NOT NULL,
    percentage DECIMAL(5,2) NOT NULL,
    category_scores JSON COMMENT 'JSON object with category-wise scores',
    taken_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE
);

-- =============================================
-- CAREERS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(150) NOT NULL,
    stream ENUM('Science', 'Commerce', 'Arts', 'Any') NOT NULL,
    description TEXT,
    avg_salary VARCHAR(100),
    growth_rate VARCHAR(50),
    required_skills JSON COMMENT 'Array of required skill names',
    icon VARCHAR(50) DEFAULT 'briefcase'
);

-- =============================================
-- SKILLS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS skills (
    id INT AUTO_INCREMENT PRIMARY KEY,
    name VARCHAR(100) NOT NULL,
    category VARCHAR(100) NOT NULL,
    description TEXT
);

-- =============================================
-- USER SELECTED CAREERS
-- =============================================
CREATE TABLE IF NOT EXISTS user_careers (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    career_id INT NOT NULL,
    selected_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE,
    UNIQUE KEY unique_user_career (user_id, career_id)
);

-- =============================================
-- SKILL RESOURCES TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS skill_resources (
    id INT AUTO_INCREMENT PRIMARY KEY,
    skill_id INT NOT NULL,
    title VARCHAR(200) NOT NULL,
    resource_type ENUM('Video', 'Article', 'Course', 'Book', 'Practice') NOT NULL,
    url VARCHAR(500),
    platform VARCHAR(100),
    duration VARCHAR(50),
    is_free BOOLEAN DEFAULT TRUE,
    FOREIGN KEY (skill_id) REFERENCES skills(id) ON DELETE CASCADE
);

-- =============================================
-- RECOMMENDATIONS TABLE
-- =============================================
CREATE TABLE IF NOT EXISTS recommendations (
    id INT AUTO_INCREMENT PRIMARY KEY,
    user_id INT NOT NULL,
    career_id INT NOT NULL,
    match_score DECIMAL(5,2) NOT NULL,
    generated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
    FOREIGN KEY (user_id) REFERENCES users(id) ON DELETE CASCADE,
    FOREIGN KEY (career_id) REFERENCES careers(id) ON DELETE CASCADE
);
