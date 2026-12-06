def solution(number,word):
    
    if len(word) != number:
        return 0
    
    list = []
    for i in word:
        if i not in list:
            list.append(i)
            
    word1 = ""
    for x in list:
        word1 += x
        
    return word1
    
def main():
    number = int(input().strip())
    word = input().strip()
    
    print(solution(number,word))
    
if __name__ == "__main__":
    main()
