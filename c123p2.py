class emp():
    def __init__(self):
        print("Employee created.")
    def __del__(self):
        print("Employee deleted.")

def createobj():
    print("making employee...")
    ob=emp()
    return ob

print("WE ARE CALLING FUNCTIONS")
ob=createobj()
print("program ended")