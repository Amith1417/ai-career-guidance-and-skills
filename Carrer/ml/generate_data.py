import pandas as pd
import numpy as np
import random

def generate_data(num_samples=1000):
    data = []
    
    careers = [
        # (Career, Interest, Strong Subject)
        ('Software Engineer', 'Technology', 'Computer Science'),
        ('Data Scientist', 'Research', 'Math'),
        ('Digital Marketer', 'Creativity', 'English'),
        ('Chartered Accountant', 'Finance', 'Commerce'),
        ('Graphic Designer', 'Art', 'Arts'),
        ('Business Analyst', 'Business', 'Economics'),
        ('Network Engineer', 'Technology', 'Computer Science'),
        ('Cyber Security Analyst', 'Technology', 'Computer Science')
    ]
    
    for _ in range(num_samples):
        career_info = random.choice(careers)
        career_label = career_info[0]
        interest = career_info[1]
        
        # Base scores
        math = np.random.randint(50, 100)
        science = np.random.randint(50, 100)
        aptitude = np.random.randint(5, 10)
        coding = np.random.randint(1, 10)
        communication = np.random.randint(1, 10)
        
        # Bias scores based on career to make pattern learnable
        if career_label in ['Software Engineer', 'Data Scientist', 'Network Engineer', 'Cyber Security Analyst']:
            coding = np.random.randint(7, 10)
            math = np.random.randint(70, 100)
            aptitude = np.random.randint(7, 10)
        elif career_label in ['Chartered Accountant', 'Business Analyst']:
            math = np.random.randint(80, 100)
            communication = np.random.randint(6, 10)
            coding = np.random.randint(1, 6)
        elif career_label == 'Digital Marketer':
            communication = np.random.randint(8, 10)
            coding = np.random.randint(3, 7)
        elif career_label == 'Graphic Designer':
            math = np.random.randint(40, 80)
            
        data.append({
            'math_score': math,
            'science_score': science,
            'aptitude_score': aptitude,
            'coding_score': coding,
            'communication_score': communication,
            'interest': interest,
            'career': career_label
        })
        
    df = pd.DataFrame(data)
    df.to_csv('ml/career_data.csv', index=False)
    print("Data generated at ml/career_data.csv")

if __name__ == "__main__":
    generate_data()
