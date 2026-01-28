def euclidean_distance(row1, row2):
    distance = 0.0
    # Loop through features (excluding the label at the end)
    for i in range(len(row1)-1):
        distance += (row1[i] - row2[i])**2
    return distance**0.5
def get_neighbors(train, test_row, k):
    distances = []
    for train_row in train:
        dist = euclidean_distance(test_row, train_row)
        distances.append((train_row, dist))
    
    # Sort by distance (index 1 of the tuple)
    distances.sort(key=lambda x: x[1])
    
    # Return the top k neighbors
    neighbors = []
    for i in range(k):
        neighbors.append(distances[i][0])
    return neighbors
def predict_classification(train, test_row, k):
    neighbors = get_neighbors(train, test_row, k)
    # Extract the labels (the last column)
    output_values = [row[-1] for row in neighbors]
    # Find the most frequent label
    prediction = max(set(output_values), key=output_values.count)
    return prediction
# Sample Iris-like data: [sepal_l, sepal_w, petal_l, petal_w, species]
dataset = [
    [5.1, 3.5, 1.4, 0.2, 'setosa'],
    [4.9, 3.0, 1.4, 0.2, 'setosa'],
    [7.0, 3.2, 4.7, 1.4, 'versicolor'],
    [6.4, 3.2, 4.5, 1.5, 'versicolor'],
    [6.3, 3.3, 6.0, 2.5, 'virginica'],
    [5.8, 2.7, 5.1, 1.9, 'virginica']
]
new_flower = [5.0, 3.4, 1.5, 0.2] 
label = predict_classification(dataset, new_flower, k=3)
print(f"The predicted species is: {label}")
# List of actual values from the dataset
actual = ['setosa', 'setosa', 'versicolor', 'virginica', 'versicolor']

# List of values your KNN predicted
predictions = ['setosa', 'setosa', 'virginica', 'virginica', 'versicolor']

def get_accuracy(actual, predicted):
    correct = 0
    for i in range(len(actual)):
        if actual[i] == predicted[i]:
            correct += 1
    return (correct / float(len(actual))) * 100.0

accuracy = get_accuracy(actual, predictions)
print(f"Accuracy: {accuracy}%")