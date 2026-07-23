import numpy as np
import pandas as pd

def main():
    # Create a simple pandas DataFrame using numpy arrays
    data = {
        'A': np.random.rand(5),
        'B': np.random.randint(1, 100, 5),
        'C': ['apple', 'banana', 'cherry', 'date', 'elderberry']
    }
    
    df = pd.DataFrame(data)
    
    print("Welcome to your Numpy and Pandas project!\n")
    print("Here is a sample DataFrame:")
    print(df)

if __name__ == "__main__":
    main()
