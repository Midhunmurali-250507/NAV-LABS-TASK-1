d=int(input("Enter days:"))
years=d//365
rem=d%365
weeks=rem//7
days=rem%7
print(years,"years,",weeks,"weeks and",days,"remaining days")
