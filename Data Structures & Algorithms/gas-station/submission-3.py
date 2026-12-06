class Solution:
    def canCompleteCircuit(self, gas: List[int], cost: List[int]) -> int:
        start=0
        total_gas=0
        tank=0
        for i in range(len(gas)):
            balance= gas[i]-cost[i]
            total_gas+=balance
            tank+=balance

            if tank < 0:
                start=i+1
                tank=0

        return start if total_gas >= 0 else -1 





            


            
    
            