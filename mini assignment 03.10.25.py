names=["Ibrahim", "Sana", "Crin", "Rhianna", "Lawrence", "Jason", "Sebastian", "Norik", "Ilyas", "Rei", "Mohammed"]

###### INSERTION SORT
n=len(names)
nextItem=[]

def instertionSort(names):
    for j in range(1,n):
        nextItem=names[j]
        i=j-1
        while i >= 0 and names[i] > nextItem:
            names[i+1] = names[i]
            i=i-1
        names[i+1] = nextItem
    return names

sortedNames=instertionSort(names)
print(sortedNames)



###### BUBBLE SORT
n=len(names)
temp=[]

for i in range(0, n-1):
    for j in range(0, n-i-1):
        if names[j] > names[j+1]:
            temp = names[j]
            names[j]=names[j+1]
            names[j+1] = temp
             
print(names)



###### DICTIONARY
dict = {
    "Ibrahim":"A",
    "Sana":"B",
    "Crin":"C",
    "Rhianna":"A",
    "Lawrence":"B",
    "Jason":"C",
    "Sebastian":"A",
    "Norik":"B",
    "Ilyas":"C",
    "Rei":"A",
    "Mohamed":"B",
    "Mallak":"C",
}

dictList=list(dict.items())
n=len(dictList)
nextItem=[]

def instertionSort(dictList):
    for j in range(1,n):
        nextItem=dictList[j]
        i=j-1
        while i >= 0 and dictList[i] > nextItem:
            dictList[i+1] = dictList[i]
            i=i-1
        dictList[i+1] = nextItem
    return dictList

sortedDict=instertionSort(dictList)
print(sortedDict)

dictList=list(dict.items())
n=len(dictList)
temp=[]

for i in range(0, n-1):
    for j in range(0, n-i-1):
        if dictList[j] > dictList[j+1]:
            temp = dictList[j]
            dictList[j]=dictList[j+1]
            dictList[j+1] = temp
             
print(dictList)
