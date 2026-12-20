import requests
import matplotlib.pyplot as plt

# 1. Fetch student names from a public REST API
url = "https://jsonplaceholder.typicode.com/users"
response = requests.get(url, timeout=15)
response.raise_for_status()
data = response.json()[:5]  # Take the first 5 students

# Assumption: API doesn't provide test scores, so we pair the names with sample scores
students = [user["name"].split()[0] for user in data]
scores = [78, 92, 65, 88, 81]

# 2. Calculate the average score
average_score = sum(scores) / len(scores)
print("Students:", students)
print("Scores:", scores)
print(f"Average Score: {average_score:.2f}")

# 3. Create a bar chart
plt.bar(students, scores, color="skyblue")
plt.axhline(average_score, color="red", linestyle="--", label=f"Average ({average_score:.1f})")

plt.title("Student Test Scores")
plt.xlabel("Students")
plt.ylabel("Scores")
plt.ylim(0, 100)
plt.legend()

# 4. Show the chart
plt.show()