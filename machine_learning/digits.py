"""Recognize handwritten digits with k-nearest neighbors.

Setup:  pip install scikit-learn matplotlib
Run:    python digits.py
"""
import matplotlib.pyplot as plt
from sklearn.datasets import load_digits
from sklearn.metrics import confusion_matrix
from sklearn.model_selection import train_test_split
from sklearn.neighbors import KNeighborsClassifier

digits = load_digits()

# Hold back a quarter of the images so the model is tested on ones it has never seen.
x_train, x_test, y_train, y_test, _, images_test = train_test_split(
    digits.data, digits.target, digits.images, random_state=11)

knn = KNeighborsClassifier(n_neighbors=3)
knn.fit(X=x_train, y=y_train)

predicted = knn.predict(x_test)
expected = y_test
wrong = [(int(p), int(e)) for p, e in zip(predicted, expected) if p != e]

print(f'Images in the dataset: {len(digits.data)}')
print(f'Trained on {len(x_train)}, tested on {len(x_test)}')
print(f'Accuracy: {knn.score(x_test, y_test):.2%}')
print(f'Wrong guesses (predicted, actual): {wrong}')
print(confusion_matrix(y_true=expected, y_pred=predicted))

# Show the first 24 test images with the model's guess above each one.
figure, grid = plt.subplots(nrows=4, ncols=6, figsize=(9.6, 5.4), facecolor='#e9edf4')
for axes, image, guess, answer in zip(grid.ravel(), images_test, predicted, expected):
    axes.imshow(image, cmap=plt.cm.gray_r)
    axes.set_xticks([])
    axes.set_yticks([])
    axes.set_title(f'Guess: {guess}', fontsize=11, color='#16233b' if guess == answer else '#b4431f')
plt.tight_layout()
plt.savefig('digits.png', dpi=130)
