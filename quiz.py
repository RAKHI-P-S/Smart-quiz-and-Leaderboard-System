questions=[{"question":"What is the capital of India?","options":["A. Mumbai", "B. Delhi", "C. Chennai", "D. Kolkata"],"answer":"B",},
           {  "question": "Who developed Python?",
        "options": ["A. Dennis Ritchie", "B. James Gosling", "C. Guido van Rossum", "D. Elon Musk"],
        "answer": "C"},{"question": "Which symbol is used for comments in Python?",
        "options": ["A. //", "B. <!-- -->", "C. #", "D. **"],
        "answer": "C"},{ "question": "What is 5 + 7?",
        "options": ["A. 10", "B. 12", "C. 14", "D. 15"],
        "answer": "B"},{"question": "Which keyword is used to create a function in Python?",
        "options": ["A. function", "B. define", "C. fun", "D. def"],
        "answer": "D"},{ "question": "Which data type stores True or False values?",
        "options": ["A. int", "B. string", "C. bool", "D. float"],
        "answer": "C"},{ "question": "What does CPU stand for?",
        "options": [
            "A. Central Processing Unit",
            "B. Computer Processing Unit",
            "C. Central Program Utility",
            "D. Control Processing Unit"
        ],
        "answer": "A"},{"question": "Which loop is used when the number of iterations is known?",
        "options": ["A. while loop", "B. infinite loop", "C. for loop", "D. nested loop"],
        "answer": "C"},{"question": "Which file mode is used to append data into a file?",
        "options": ["A. r", "B. w", "C. x", "D. a"],
        "answer": "D"},{"question": "Which operator is used for equality checking in Python?",
        "options": ["A. =", "B. ==", "C. !=", "D. >="],
        "answer": "B"}]

def startquiz():  
    score=0
    for q in questions:
        print(q["question"])
        for opt in q["options"]:
            print(opt)
        user_answer=input("Enter your answer=")  
       
        if user_answer.upper()==q["answer"]:
            score+=1
            print("\nyour answer is correct\n")  
        else:
            print("Wrong answer\n")    
    print("Your total score is =",score)     
    if score>=3:
        print("Conguragulations you are pass.....")
    else:
        print("Bad luck you failed try next time......") 

    file=open("smartquiz.txt","a")
    file.write(name +"="+str(score)+"\n")
    file.close()    
       



def showleaderboard():
    print("\n===== LEADERBOARD =====")
    file=open("smartquiz.txt","r")
    for data in file:
        print(data)
    file.close()    

def updatequestions():
    print("Update Question Feature Coming Soon")



print("***********Welcome to Smart Quiz***********")
name=input("Enter your name = ")
while True:
    print("\nMake a choice")
    choice=int(input("1.Start quiz\n2.Show leader board\n3.Update questions\n4.exist\nenter you choice ="))
    if choice==1:
        startquiz() 
    elif choice==2:
        showleaderboard()
    elif choice==3:
        updatequestions()
    elif choice==4:
        print("Thank you for using Smart Quiz")
        break    
    else:
        print("Invalid choice")



     