-- Sample Data for AI Career Guidance System
USE career_guidance_db;

-- Insert Skills
INSERT INTO skills (name) VALUES 
('Python'), ('Java'), ('SQL'), ('Machine Learning'), ('Data Analysis'), 
('Web Development'), ('React'), ('Flask'), ('Communication'), ('Management'),
('Accounting'), ('Finance'), ('Marketing');

-- Insert Careers
INSERT INTO careers (title, description, avg_salary, demand_level) VALUES
('Data Scientist', 'Analyzes complex data to help organizations make decisions.', '$100,000', 'High'),
('Software Engineer', 'Develops and maintains software applications.', '$90,000', 'High'),
('Digital Marketer', 'Promotes products/brands via electronic media.', '$60,000', 'Medium'),
('Chartered Accountant', 'Handles financial records and audits.', '$80,000', 'High');

-- Map Skills to Careers
-- Data Scientist needs Python, SQL, ML, Data Analysis
INSERT INTO career_skills (career_id, skill_id) VALUES 
(1, 1), (1, 3), (1, 4), (1, 5);

-- Software Engineer needs Python, Java, SQL, Web Dev, Flask
INSERT INTO career_skills (career_id, skill_id) VALUES 
(2, 1), (2, 2), (2, 3), (2, 6), (2, 8);

-- Digital Marketer needs Marketing, Communication
INSERT INTO career_skills (career_id, skill_id) VALUES 
(3, 9), (3, 13);

-- Accountant needs Accounting, Finance
INSERT INTO career_skills (career_id, skill_id) VALUES 
(4, 11), (4, 12);

-- Insert Courses
INSERT INTO courses (title, provider, link, skill_id, difficulty) VALUES
('Python for Everybody', 'Coursera', 'https://coursera.org/python', 1, 'Beginner'),
('Machine Learning A-Z', 'Udemy', 'https://udemy.com/ml', 4, 'Intermediate'),
('Full Stack Web Dev', 'Udemy', 'https://udemy.com/web', 6, 'Beginner'),
('Financial Accounting', 'Harvard', 'https://online.harvard.edu', 11, 'Advanced');
