class Counter:
    def __init__(self): self.v=0
    def increment(self): self.v+=1
    def decrement(self): self.v=max(0,self.v-1)
    def get_value(self): return self.v
