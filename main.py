print("=" * 50)
print("       AI-BASED CAREER RECOMMENDATION SYSTEM")
print("=" * 50)

print("\nWelcome to Career Recommendation System!")

print("\nThis system will help you find suitable careers")
print("based on your interests, skills and favorite subjects.")

print("\nInstructions:")
print("1. Enter your personal information.")
print("2. Select your skills and interests.")
print("3. Get your career recommendations.")

print("\nLet's start your career journey!")
print("=" * 50)
# User Information Collection

print("\n--- USER INFORMATION ---")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
qualification = input("Enter your qualification: ")

print("\n--- SUBJECT INFORMATION ---")

favorite_subject = input("Enter your favorite subject: ")
strongest_subject = input("Enter your strongest subject: ")

print("\n--- SKILLS ---")

print("Examples: Problem Solving, Communication, Creativity, Mathematics, Programming, Designing")

skills = input("Enter your skills (comma separated): ").split(",")

print("\n--- CAREER INTERESTS ---")

print("Technology, Healthcare, Business, Arts, Teaching")

interests = input("Enter your career interests (comma separated): ").split(",")

print("\n--- WORKING STYLE ---")

print("Office Work, Remote Work, Team-Based Work, Creative Work, Field Work")

work_style = input("Enter your preferred working style: ")

print("\nInformation collected successfully!")
print("\n--- USER INFORMATION ---")

name = input("Enter your name: ")
age = int(input("Enter your age: "))
qualification = input("Enter your qualification: ")

print("\n--- SUBJECT INFORMATION ---")

favorite_subject = input("Enter your favorite subject: ")
strongest_subject = input("Enter your strongest subject: ")

print("\n--- SKILLS ---")

skills = input("Enter your skills (comma separated): ").split(",")

print("\n--- CAREER INTERESTS ---")

interests = input("Enter your career interests (comma separated): ").split(",")

print("\n--- WORKING STYLE ---")

work_style = input("Enter your preferred working style: ")

print("\nInformation collected successfully!")
# Career Recommendation Logic

def recommend_careers(skills, interests):

    recommendations = []

    if "Programming" in skills and "Mathematics" in skills:
        recommendations.append("Data Scientist")
        recommendations.append("AI Engineer")

    if "Programming" in skills and "Problem Solving" in skills:
        recommendations.append("Software Engineer")
        recommendations.append("Web Developer")

    if "Creativity" in skills and "Designing" in skills:
        recommendations.append("Graphic Designer")

    if "Communication" in skills and "Business" in interests:
        recommendations.append("Digital Marketer")

    if "Technology" in interests and "Problem Solving" in skills:
        recommendations.append("Cybersecurity Analyst")

    if "Biology" in skills and "Healthcare" in interests:
        recommendations.append("Doctor")

    if "Mathematics" in skills and "Business" in interests:
        recommendations.append("Accountant")

    if "Teaching" in interests and "Communication" in skills:
        recommendations.append("Teacher")

    return recommendations


# Display Recommendations

recommendations = recommend_careers(skills, interests)

print("\n--- YOUR CAREER RECOMMENDATIONS ---")

if recommendations:
    for career in recommendations:
        print("-", career)
else:
    print("No matching career found. Try different skills or interests.")