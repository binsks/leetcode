class Solution:
    def findRestaurant(self, list1,list2):
        min=float('inf')
        temp=[]
        for i in range(len(list1)):
            for j in range(len(list2)):
                if list1[i]==list2[j]:
                        if i+j<min:
                            min=i+j
                            temp=[list1[i]]
                        elif i+j==min:
                            temp.append(list1[i])

        return temp