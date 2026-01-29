import random

class CareerChatbot:
    def __init__(self):
        self.rules = {
            'hello': ['Hi there! How can I help you with your career?', 'Hello! Ask me anything about career paths.'],
            'resume': ['You can upload your resume in the dashboard to get skill analysis.', 'Make sure your resume highlights your projects and skills.'],
            'career': ['I can suggest careers based on your aptitude and interests. Go to the dashboard to take the test.', 'Popular careers now include Data Science, AI, and Digital Marketing.'],
            'python': ['Python is a great language for Data Science and Web Development.', 'You can learn Python on Coursera or Udemy.'],
            'salary': ['Salaries depend on the role and location. Tech roles generally pay well.', 'Data Scientists earn around $100k on average.'],
            'default': ['I am not sure I understand. Can you rephrase?', 'I am an AI bot specialized in career guidance. Ask me about skills or jobs.']
        }

    def get_response(self, message):
        message = message.lower()
        
        for key in self.rules:
            if key in message and key != 'default':
                return random.choice(self.rules[key])
                
        return random.choice(self.rules['default'])

chatbot = CareerChatbot()
