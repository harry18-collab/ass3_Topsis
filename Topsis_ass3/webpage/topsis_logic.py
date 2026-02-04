import pandas as pd
import numpy as np

def run_topsis(input_file, weights, impacts, output_file):
    if input_file.endswith(".xlsx"):
        data = pd.read_excel(input_file)
    else:
        data = pd.read_csv(input_file)

    matrix = data.iloc[:, 1:].astype(float)

    weights = list(map(float, weights.split(',')))
    impacts = impacts.split(',')

    norm = np.sqrt((matrix ** 2).sum(axis=0))
    weighted = (matrix / norm) * weights

    ideal_best, ideal_worst = [], []
    for i in range(len(impacts)):
        if impacts[i] == '+':
            ideal_best.append(weighted.iloc[:, i].max())
            ideal_worst.append(weighted.iloc[:, i].min())
        else:
            ideal_best.append(weighted.iloc[:, i].min())
            ideal_worst.append(weighted.iloc[:, i].max())

    s_plus = np.sqrt(((weighted - ideal_best) ** 2).sum(axis=1))
    s_minus = np.sqrt(((weighted - ideal_worst) ** 2).sum(axis=1))

    score = (s_minus / (s_plus + s_minus)) * 100

    data["Topsis Score"] = score.round(2)
    data["Rank"] = data["Topsis Score"].rank(ascending=True).astype(int)
    data.to_csv(output_file, index=False)
