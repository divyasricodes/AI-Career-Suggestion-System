print("Welcome to AI Career Suggestion System")

ds_score = 0
dev_score = 0
design_score = 0
cyber_score = 0

coding = input("Do you like coding? (yes/no): ")
math = input("Are you strong in mathematics? (yes/no): ")
design = input("Do you like designing? (yes/no): ")
problem = input("Do you enjoy problem solving? (yes/no): ")

if coding == "yes":
    ds_score += 2
    dev_score += 2
    cyber_score += 2

if math == "yes":
    ds_score += 2

if design == "yes":
    design_score += 3

if problem == "yes":
    ds_score += 2
    dev_score += 2
    cyber_score += 2

max_score = max(ds_score, dev_score, design_score, cyber_score)

if max_score == ds_score:
    print("Suggested Career: Data Scientist")
elif max_score == dev_score:
    print("Suggested Career: Software Developer")
elif max_score == design_score:
    print("Suggested Career: UI/UX Designer")
else:
    print("Suggested Career: Cyber Security Analyst")
