import sys
import pandas as pd
import numpy as np
import os

def error(msg):
    print(f"Error: {msg}")
    sys.exit(1)
def run_topsis(input_file,weights,impacts,output_file):
     #file not found
    if not os.path.exists(input_file):
        error("input file not found")

    try:
        if input_file.endswith(".xlsx"):
            data=pd.read_excel(input_file)
        else:
            data=pd.read_csv(input_file)
    except:
        error("file read not possible")


    #minimum 3 columns
    if data.shape[1] < 3:
        error("input file must contain more than 3 columns")

    #conversion of weights & impacts
    try:
        weights=list(map(float, weights.split(',')))
    except:
        error("weights must be numeric and separated by commas")

    impacts=impacts.split(',')

    #check impacts validity
    for i in impacts:
        if i not in ['+', '-']:
            error("impacts must be either '+' or '-'")

    #count match
    num_cols=data.shape[1]-1
    if len(weights)!=num_cols or len(impacts)!=num_cols:
        error("no of weights,impacts and columns must be same")

    #numeric check(2nd to last column)
    try:
        matrix=data.iloc[:, 1:].astype(float)
    except:
        error("columns must contain numeric values only")

    #TOPSIS

    #step 1:normalize
    norm=np.sqrt((matrix ** 2).sum(axis=0))
    normalized=matrix / norm

    #Step 2:weighted normalized matrix
    weighted=normalized * weights

    #step 3:ideal best & worst
    ideal_best=[]
    ideal_worst=[]

    for i in range(num_cols):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    ideal_best=np.array(ideal_best)
    ideal_worst=np.array(ideal_worst)

    #step 4:distance calculation
    s_plus=np.sqrt(((weighted-ideal_best)** 2).sum(axis=1))
    s_minus=np.sqrt(((weighted-ideal_worst)** 2).sum(axis=1))

    #step 5:topsis score
    score=(s_minus/(s_plus+s_minus))*100

    #Rank
    data['Topsis Score']=score.round(2)
    data['Rank']=data['Topsis Score'].rank(ascending=True).astype(int)

    #Save output
    data.to_csv(output_file,index=False)

def main():
    #check number of arguments
    if len(sys.argv) != 5:
        error("Usage: python topsis.py <InputDataFile> <Weights> <Impacts> <OutputResultFileName>")

    input_file=sys.argv[1]
    weights=sys.argv[2]
    impacts=sys.argv[3]
    output_file=sys.argv[4]

    run_topsis(input_file,weights,impacts,output_file)

if __name__ == "__main__":
    main()
