
#        s/n=1

marks =[95, 78, 45, 88, 67, 91, 39, 84] 
def grade(marks):
    if marks<=50:
       return "f"
    elif marks >= 90:
       return  "A"
    elif  75<= marks <=85:
        return"B"
    elif 50<= marks <=74:
         return "c"
    else:
        return"f"                     
grade=list(map(grade,marks))
print(grade)



#        s/n=2



prices = [1200, 850, 430, 1999, 560]
def apply_discount(price):
    return price-price*0.15
result=list(map(apply_discount,prices))
print(result)


#        s/n=3



employees = [
("Rahul", 42000),
("Priya", 65000),
("John", 72000),
("Asha", 38000),
("Kiran", 54000)
]

results=list(map(lambda emp:emp[0],filter(lambda emp:emp[1] >=50000 ,employees )))

print(results)



#       s/n=4


asswords = [
"abc123",
"welcome123",
"hi",
"Python@2026",
"pass",
"developer"
]
strong_pass=list(map(lambda x:x.upper(),filter(lambda x:len(x)>=8,passwords))) 
print(strong_pass)



#       s/n=5


movies = [
("Leo", 8.4),
("Master", 7.2),
("Vikram", 8.8),
("Beast", 5.6),
("Jailer", 8.1),
("Varisu", 6.4)
]
rate=list(filter(lambda x:x[1]>8.0,movies))
mov=list(map(lambda x:x[0].upper(),movies))
movies=list(map(lambda x:x[0],rate))
rating=list(map(lambda x:x[1],rate))
average_rating = round(sum(rating) /len(rate),2)
print("movies", movies)
print("rating",rating)
print("Average Rating:", average_rating)




