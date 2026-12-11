class Solution:
    def maxSatisfied(self, customers: List[int], grumpy: List[int], minutes: int) -> int:
        # we should find the window of size minutes that comtains the biggest loss and apply the method there
        # we can calculate loss by looking at a window of size minutes
        # and then adding together the indexes in customers that have a 1 in grumpy
        l = 0 
        res = 0
        loss = 0
        maxLoss = 0

        total = 0

        for r in range(len(customers)):
            if grumpy[r] == 0:
                total += customers[r]
            if grumpy[r] == 1:
                loss += customers[r]

            if r - l + 1 > minutes:
                print("here")
                if grumpy[l] == 1:
                    loss -= customers[l]
                #elif grumpy[l] == 0:
                    #total -= customers[l]
                
                l += 1
                

            if r - l + 1 == minutes:
                maxLoss = max(maxLoss, loss)
                res = max(res, total + maxLoss)
            print(customers[r],grumpy[r], total, loss)
            
            
        return res