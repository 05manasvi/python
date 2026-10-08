students ={
    101:{"name": "manasvi","scores":[70,65,98]},
    102:{"name": "tirthraj","scores":[80,59,97]},
    103:{"name": "raj","scores":[80,65,98]},
    104:{"name": "samya","scores":[70,65,98]},
    105:{"name": "patil","scores":[90,57,98]},

}
for sid , details in students.items():
    avg = sum(details["scores"])/ len(details["scores"])
    details["average"] = avg
    details["passed"] = avg >=50 #boolen flag

print("Students Who Passed: ")
for sid,details in students.items():
    if details["Passed"]==True:
        print(details["Name"])
