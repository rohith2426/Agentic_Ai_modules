#1.artificial intelligence is the simulation of human intelligence processes by machines, especially computer systems. These processes include learning ( the acquisition of information and rules for using the information), reasoning, and self correction.

#2. An AI agent is a system that uses artificial intelligenctasks on a user’s behalf.

#3.Chatbot: Mainly answers questions and communicates with users.
#AI Agent: Understands the task, makes decisions, and takes action to complete it.
#Example: A chatbot tells you how to book a ticket, while an AI agent can book the ticket for you.

#4. What does autonomous decision-making mean?
#Autonomous decision-making means a system can make its own decisions and perform tasks without needing human instructions at every step.
#Example: A self-driving car automatically detects obstacles and applies the brakes.



def student_agent(question):
    question = question.lower()

    if "timing" in question:
        return "College timing is 9 AM to 4 PM."

    elif "assignment" in question:
        return "Please check your subject assignment deadline."

    elif "placement" in question:
        return "Start preparing aptitude, Python and communication skills."

    elif "exam" in question:
        return "Prepare unit-wise notes and practise previous questions."
    
    elif "attendance" in question:
        return "You need to maintain at least 75% attendance to be eligible for exams."
    
    elif "timetable" in question:
        return "You can check your timetable on the college website or student portal."
    
    elif "exit" in question:
        return "Thank you for using the AI student assistant. Goodbye!"

    else:
        return "Sorry, I need more information."


print("AI STUDENT ASSISTANT")

while True:
    user_input = input("\nAsk your question: ")

    if user_input.lower() == "exit":
        print("Thank you!")
        break

    response = student_agent(user_input)
    print("Agent:", response)





#feature 1 : The AI student assistant can answer questions for attendance and exam preparation.

#feature 2 : The AI student assistant can provide information about timetables.



# Answers


#1.B. Work toward a goal by observing, deciding and acting
#2.A. Tool
#3.B. Retain relevant previous information
#4.C. Python
#5.A. It can plan and take actions using tools


#the AI student assistant can answer questions related to college timing, assignments, placements, exams, attendance, and timetables. It can also provide guidance on how to prepare for exams and maintain attendance.
#this program demonstrates the use of an AI agent to assist students with their academic queries, showcasing the capabilities of artificial intelligence in understanding and responding to user inputs effectively.
#the working of the AI student assistant involves processing user questions, identifying keywords, and providing relevant responses based on predefined conditions. The agent can handle multiple queries and provide useful information to students in a conversational manner.
#the program can be further enhanced by integrating more advanced natural language processing techniques, allowing it to understand a wider range of questions and provide more personalized responses. Additionally, incorporating machine learning algorithms could enable the assistant to learn from user interactions and improve its performance over time.




#the most challenging part of this task was designing the logic to accurately interpret user questions and provide relevant responses. Ensuring that the AI agent could handle a variety of queries while maintaining clarity and usefulness in its answers required careful planning and testing.

# the Feature would i add next is to implement a feature that allows the AI student assistant to provide reminders for upcoming deadlines and events. This could include notifications for assignment due dates, exam schedules, and important college events. By integrating a calendar system, the assistant could proactively alert students about their academic responsibilities, helping them stay organized and manage their time effectively.

#real-world problem that could be solved using an AI agent is the challenge of managing student workload and deadlines. Many students struggle to keep track of assignments, exams, and other academic responsibilities, leading to stress and missed deadlines. An AI agent could serve as a personal academic assistant, providing timely reminders, organizing schedules, and offering study tips based on individual learning patterns. This would help students stay on top of their academic commitments, improve time management skills, and ultimately enhance their overall academic performance.