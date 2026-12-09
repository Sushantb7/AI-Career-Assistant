def get_user_info():
    user_name = input("Please enter your name: ")
    return user_name

def get_career_advice(goal):
    if goal.lower() == "ai engineer":
        return "As an AI Engineer, you will need strong programming skills, knowledge of machine learning algorithms, and experience with data analysis."
    else:
        return "That's a great career goal! Make sure to research the specific skills and qualifications needed for your desired job."


print("Hello, AI Career Assistant!")

name = get_user_info()
print("Hello", name)

career_goal = input("What job are you interested in? ")
print("Interesting! You are interested in becoming a", career_goal)

Skills = input("What skills do you have that are relevant to this job? ")
print("Great! Your skills in", Skills, "will be valuable for your career goal of", career_goal)

if career_goal.lower() == "ai engineer":
    print("As an AI Engineer, you will need strong programming skills, knowledge of machine learning algorithms, and experience with data analysis.")
else:
    print("That's a great career goal! Make sure to research the specific skills and qualifications needed for your desired job.")  
    
