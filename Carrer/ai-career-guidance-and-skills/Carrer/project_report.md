# Final Year Project Report Content

## 1. Abstract
The "AI-Based Smart Career Guidance & Skill Recommendation System" is a web-based application designed to assist students in making informed career decisions. Leveraging Machine Learning (Random Forest) and Natural Language Processing (NLP), the system analyzes a student's academic performance, aptitude, and interests to recommend the most suitable career paths. Additionally, it features a resume analyzer to identify skill gaps and provides personalized course recommendations to bridge those gaps. An integrated AI chatbot offers real-time career counseling, making the system a comprehensive tool for career planning.

## 2. Problem Statement
In the current educational landscape, students often struggle to choose the right career path due to a lack of personalized guidance and awareness of industry requirements. Traditional counseling is often inaccessible or expensive. Furthermore, there is a significant gap between academic learning and industry expectations, leading to low employability. Existing systems often lack a holistic approach that combines aptitude analysis with skill gap identification and learning resource recommendations.

## 3. Objectives
- To develop an AI-driven system that predicts suitable career paths based on student profiles.
- To implement a Resume Analyzer that extracts skills and suggests improvements.
- To provide personalized course and certification recommendations based on identified skill gaps.
- To create an interactive AI Chatbot for instant career-related queries.
- To provide an Admin Dashboard for managing career data and analyzing user trends.

## 4. Methodology
The system follows a modular architecture:
- **Data Collection**: Student data (grades, interests, skills) is collected via a structured form.
- **Preprocessing**: Data is cleaned and encoded. Resume PDFs are parsed using NLP techniques to extract text.
- **Machine Learning**: A Random Forest Classifier is trained on a synthetic dataset connecting aptitude scores to career paths.
- **Recommendation Engine**: The trained model predicts the career, and SQL queries fetch relevant courses for the required skills.
- **Web Development**: Flask serves as the backend framework, managing routes and database interactions (MySQL). The frontend is built with HTML/CSS/Bootstrap.

## 5. System Architecture
- **Presentation Layer**: HTML5, CSS3, JavaScript (User Interface).
- **Application Layer**: Flask (Python) handles business logic, auth, and API requests.
- **Data Layer**: MySQL Database stores user profiles, careers, skills, and course data.
- **AI/ML Layer**: Scikit-learn for prediction, NLTK/Spacy for text processing.

## 6. Future Scope
- **Integration with Real Job Portals**: API integration to show live job openings.
- **Advanced NLP**: Using Transformer models (BERT/GPT) for more accurate resume parsing and chatbot responses.
- **Psychometric Tests**: incorporating standard psychological tests for deeper personality analysis.
- **Mobile App**: Developing a React Native mobile application for better accessibility.
