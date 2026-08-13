"""Since you know the FIFA games only receive K
 improvements every year, and you know you entered
the FreezeChamber 9000 in the year 2022, you can determine what year
it is.

Input
The input consists of two lines. The first line contains an integer N
the number of improvements since you were frozen. 
The second line contains an integer K
the number of improvements the game receives every year. 
Every year there is one new version of the game released
 and it’s released on the first day of the year."""
n=int(input("enter N:"))
k=int(input("enter K:"))
year = 2022 + (n/k)
print(year)
# reversed string
text=input("enter a string to reverse:")
print("".join(reversed(text)))
#text.reverse()

