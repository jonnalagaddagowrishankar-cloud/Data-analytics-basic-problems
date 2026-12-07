# 1. Find the smallest of two numbers
def smallest(a,b):
    if a < b:
        print(a)
    else:
        print(b)
smallest(50,30)
smallest(20,40)
smallest(85,25)

# 2. Positive, Negative or Zero
def checknumber(num):
    if num > 0:
        print(num,"is Positive.")
    elif num < 0:
        print(num,"is Negative.")
    else:
        print(num,"is Zero.")

checknumber(-3)

# 3. Reverse a Number's Digit
def reversenumber(num):
    num = str(num)
    for i in range(len(num)-1,-1,-1):
        print(num[i])

reversenumber(12345)

# 4. Print Each Character and its position
def charposition(name):
    for i in range(len(name)):
        
        print(name[i],i)

charposition("Karthik")

# 5. Count Vowels and Consonants
def countletters(name):
     vowels = ["a","e","i","o","u"]
     
     vowel_count = 0
     consonant_count = 0
     for i in range(len(name)):
         if name[i].lower() in vowels:
             vowel_count += 1
         else:
             consonant_count += 1

     print("Vowels:",vowel_count)
     print("Consonants:",consonant_count)         
          
countletters("Karthik")

# 6. Find the largest number in the list
def largest(num):
    max = num[0]
    for i in range(len(num)):
        if num[i] > max:
            max = num[i]
    print("Largest Number:",max)

largest([10,45,20,85,30])

# 7. Find the smallest number in the list
def smallest(num):
    min = num[0]
    for i in range(len(num)):
        if num[i] < min:
            min = num[i]
    print("Smallest Number",min)

smallest([45,12,67,8,90])

# 8. Count Even and Odd Numbers
def evenodd(num):
    even = 0
    odd = 0
    for i in range(len(num)):
        if num[i] % 2 == 0:
            even +=1
        else:
            odd +=1
    print("Even:",even)
    print("Odd:",odd)

evenodd([1,2,3,4,5,6,7,8,9,10])

# 9. Find the second largest number
def secondlargest(num):
    second_largest = 0
    for i in range(len(num)):
        if num[i] > second_largest:
            second_largest = num[i]
        elif num[i] != second_largest and num[i] < second_largest:
         print("Second_largest:",second_largest)

secondlargest([10,20,30,40,50])


# 10. Count Uppercase and lowercase letters
def countcase(name):
    uppercase = 0
    lowercase = 0
    for i in range(len(name)):
        if name[i].isupper():
           uppercase += 1
        elif name[i].islower():
            lowercase += 1
    print("Uppercase:",uppercase)
    print("Lowercase:",lowercase)

countcase("KarTHik")

# 11. Print Only Vowels
def printvowels(name):
    vowels = ["a","e","i","o","u"]
    vowels_count = 0
    for i in range(len(name)):
        if name[i] in vowels:
            vowels_count += 1
    print("Vowels:",vowels_count)

printvowels("Krishna")

# 12. Calculate the sum of positive and negative numbers
def sumpositive_negative(num):
    positive = 0
    negative = 0
    for i in range(len(num)):
        if num[i] > 0:
            positive = positive + num[i]
        elif num[i] < 0:
            negative = negative + num[i]
    print("Positive:",positive)
    print("Negative:",negative)

sumpositive_negative([10,-5,20,-15,30])

# 13. Count Numbers greater than a Given Number
def countgreater(num,n):
    a = 0
    for i in range(len(num)):
        if num[i] > n:
            a += 1
    print(a)

countgreater([10,25,40,15,60],20)

# 14. Check whether a string is a palindrome.
def palindrome(name):
    reverse = ""
    for i in range((len(name)-1,-1,-1)):
        reverse += name[i]
    print(reverse)
    pass
        
# 15. Find the second smallest number
def smallest(num):
    smallest = 0
    second = 0
    for i in range(len(num)):
        if num[i] < smallest:
            second = smallest
            smallest = num[i]
        elif num[i] < smallest and num[i] != smallest:
            second = num[i]
    print("Smallest Number:",smallest)

smallest([50,10,30,20,40])


# 16. Find the frequency of the number
def frequency(name, ch):
    count = 0
    for i in range(len(name)):
        if name[i] == ch:
            count += 1
    print("Frequency of",ch,":",count)

frequency("programming","g")

# 17. Seperate Numbers Based On Divisibility by 3 and 5
def checkdivisibility(num):
    Both = 0
    Divisibility_by_3 = 0
    Divisibility_by_5 = 0 
    Neither = 0
    for i in range(len(num)):
        if num[i] % 3 == 0 and num[i] % 5 == 0:
            Both += 1
        elif num[i] % 3 == 0 and not num[i] % 5 == 0:
            Divisibility_by_3 += 1
        elif num[i] % 5 == 0 and not num[i] % 3 == 0:
            Divisibility_by_5 += 1
        else:
            Neither += 1
    print("Both:",Both)
    print("Divisibility by 3:",Divisibility_by_3)
    print("Divisibility by 5:",Divisibility_by_5)
    print("Neither:",Neither)

checkdivisibility([3,5,15,10,7,30,9])

# 18. Find the longest word
def longestword(words):
    longest_word = 0
    for i in range(len(words)):
        if len(words) > longest_word:
            longest_word = longest_word + 1
    print("Longest word:",longest_word)

longestword(["Ram","Karthik","Ravi","Krishna"])

# 19. Check whether all numbers are positive
def checkpositive(num):
    count = 0
    for i in range(len(num)):
        if num[i] > 0:
           count += 1
        
        if count == len(num):
            print("All Positive")
        else:
           print("Contains Negative Numbers")

checkpositive([10,-20,30])    

print("Practising GIT and GIT HUB")



print("Hello")
