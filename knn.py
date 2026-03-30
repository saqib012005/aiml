from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier
from sklearn import datasets
import pandas as pd

# Load Iris dataset
iris = datasets.load_iris()
print("Iris Dataset Loaded...\n")

# Print the dataset (features and labels)
iris_df = pd.DataFrame(data=iris.data, columns=iris.feature_names)
iris_df['target'] = iris.target
print("\nComplete Iris Dataset:")
print(iris_df.to_string(index=False))

# Split data into training and test sets
x_train, x_test, y_train, y_test = train_test_split(
    iris.data, iris.target, test_size=0.2, random_state=42
)

# Display target labels
print("Target Labels:")
for i in range(len(iris.target_names)):
    print("Label", i, ":", iris.target_names[i])
print("\n")

# Initialize KNN classifier with k=3
classifier = KNeighborsClassifier(n_neighbors=3)

# Train the classifier
classifier.fit(x_train, y_train)

# Predict the test data
y_pred = classifier.predict(x_test)

# Display predictions
print("Predictions:\n")
correct = 0
incorrect = 0

for i in range(len(x_test)):
    actual_label = y_test[i]
    predicted_label = y_pred[i]
    status = "Correct" if actual_label == predicted_label else "Wrong"

    if status == "Correct":
        correct += 1
    else:
        incorrect += 1

    print(f"Sample: {x_test[i]}, Actual: {iris.target_names[actual_label]}, "
          f"Predicted: {iris.target_names[predicted_label]} -> ({status})")

# Print summary
print("\nSummary:")
print("Total Samples:", len(y_test))
print("Correct Predictions:", correct)
print("Wrong Predictions:", incorrect)
print("Accuracy:", classifier.score(x_test, y_test))
