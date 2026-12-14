import matplotlib.pyplot as plt

languages = ['Python', 'Java', 'C']
students = [50, 30, 20]

plt.pie(students, labels=languages, autopct='%1.1f%%')
plt.show()