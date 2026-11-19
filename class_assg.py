# #write a program to read a file and count how many vowels are present in its content 
# #vowels="aeiou"
# #count=0
# #with open("file2.txt",'r') as f:
#    # data = f.read()

#  #   for ch in data.lower():
#   #         count+=1
# #    print(f"There are {count} vowels in file2.txt")


# #read all lines from the file into a list .print the total number of lines and display the 2nd and 4th line.
# #with open("file3.txt",'r') as f:
#  #    lines=f.readlines()

# #print("Total numbers of lines are",len(lines))
# #if len(lines)>=2:
#  #    print("2nd Line: ",lines[1])
# #if len(lines)>=4:
#  #  print("4th line: ",lines[3])


# # take a sentence from the user , split it into words and store them in a list . print the longest word 

# sentence = input("Enter a sentence: ")

# words = sentence.split()

# print("List of words:", words)

# longest = max(words, key=len)

# print("Longest word:", longest)



with open("file3.txt", "r") as f:
    content = f.read()
words = content.split()
print("Total number of words:", len(words))
unique_words = set(words)
print("Unique words:")
for word in unique_words:
    print(word)