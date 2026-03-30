import csv
import os

file_path = 'enjoysport1.csv'

if not os.path.exists(file_path):
    print(f"Error: The file '{file_path}' was not found.")
    print("Please upload 'enjoysport1.csv' to the /content/ directory or ensure the path is correct.")
else:
    with open(file_path) as f:
        reader = csv.reader(f)
        data = list(reader)

    # Training data from CSV file
    print("Training data:")
    for row in data:
        print(row)
    print("---------------------------------------------------")

    attr_len = len(data[0]) - 1

    # Initialize Specific and General Hypothesis
    S = ['0'] * attr_len
    G = ['?'] * attr_len
    temp = []  # altered G

    print("The Hypothesis are")
    print("S =", S)
    print("G =", G)
    print("---------------------------------------------------")

    for row in data:
        if row[-1] == 'yes':
            j = 0
            for col in row:
                if col != 'yes':
                    if col != S[j] and S[j] == '0':
                        S[j] = col
                    elif col != S[j] and S[j] != '0':
                        S[j] = '?'
                    j += 1

            for j in range(0, attr_len):
                for k in temp:
                    if k[j] != S[j] and k[j] != '?':
                        temp.remove(k)

        if row[-1] == 'no':
            j = 0
            for col in row:
                if col != 'no':
                    if col != S[j] and S[j] != '?':
                        G[j] = S[j]
                        temp.append(G)
                        G = ['?'] * attr_len
                    j += 1

            print("S =", S)
            if len(temp) == 0:
                print("G =", G)
            else:
                print("G =", temp)
