students = []

scoreDictionary = {}
finalScoreDictionary = {}
letterGradeDictionary = {}

studentCount = int(input("How many students are in your class?: "))
print()


for i in range(studentCount):

  print()
  name = input("What is the students name?: ")
  print()

  students.append(name)
  
  score1 = int(input("What is their first score?: "))
  score2 = int(input("What is their second score?: "))
  score3 = int(input("What is their third score?: "))
  print()

  scoreDictionary[name] = [score1, score2, score3]


def CalculateAverage(scoreList):

  sumOfScores = 0
  for score in scoreList:
    sumOfScores += score

  return round(sumOfScores/len(scoreList))
  

for student in students:
  finalScoreDictionary[student] = CalculateAverage(scoreDictionary[student])


def DetermineLetterGrade(score):

  if (score >= 90):
    return 'A'
  elif (score >= 80):
    return 'B'
  elif (score >= 70):
    return 'C'
  elif (score >= 60):
    return 'D'
  else:
    return 'F'


for student in students:
  letterGradeDictionary[student] = DetermineLetterGrade(finalScoreDictionary[student])


print("\n")
for student in students:
  print(f"{student} has a {letterGradeDictionary[student]} with {finalScoreDictionary[student]}% in the class")


