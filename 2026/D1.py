from pathlib import Path

class findID:
    def __init__(self, filename):
        script_dir = Path(__file__).resolve().parent
        input_path = script_dir / filename
        self.IDList = {}
        with open(input_path, encoding="utf-8") as file:
            for line in file:
                entry = int(line.strip())
                if entry in self.IDList.keys():
                    self.IDList[entry] += 1
                else:
                    self.IDList[entry] = 1
    def top_3(self):
        # Find top 3 IDs by frequency
        
        outcome = sorted(self.IDList, key=self.IDList.get, reverse=True)[:3]
        
        print(outcome)
        return outcome[0]*outcome[1]*outcome[2]
    def bottom_3(self):
            # Find bottom 3 IDs by frequency
            
            outcome = sorted(self.IDList, key=self.IDList.get)[:3]
            
            print(outcome)
            return outcome[0]*outcome[1]*outcome[2]
        
if __name__ == "__main__":
    filename = "D1_input.txt"
    print(findID(filename).bottom_3())