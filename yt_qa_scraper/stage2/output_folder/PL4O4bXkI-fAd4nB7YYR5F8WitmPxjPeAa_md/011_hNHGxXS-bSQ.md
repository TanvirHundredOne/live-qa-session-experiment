Questions and Answers During the Video
1. Implementation requirements
**Question**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:00:21](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=21s)

- **End:** [00:00:46](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=46s)

- **Question:** Implicit request to copy necessary code from previous exercises (least squares, ridge regression, data splitting) to begin the current exercise.



**Answer**


**Response segment 1**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:00:21](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=21s)

- **End:** [00:00:46](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=46s)

- **Addresses:** Copying code for least squares, ridge regression, and data splitting.

- **Answer:** You should copy the least squares function from exercise 2 and the ridge regression and split data functions from exercise 3 into the new project files.



**Answer status:** Fully answered



2. Cross-validation function implementation
**Question**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:00:50](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=50s)

- **End:** [00:02:09](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=129s)

- **Question:** How to implement the function that computes test and train errors for a single cross-validation subgroup?



**Answer**


**Response segment 1**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:01:00](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=60s)

- **End:** [00:02:09](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=129s)

- **Addresses:** Implementation of the cross-validation function.

- **Answer:** The function should take y and x values (training data), k indices (for the test set), lambda, and polynomial degree. The k indices are used for the test set, while the remaining indices form the training set. Run polynomial ridge regression using these parameters, compute train and test loss, and return them.



**Answer status:** Fully answered



3. Four-fold cross-validation procedure
**Question**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:02:11](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=131s)

- **End:** [00:03:29](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=209s)

- **Question:** How to perform four-fold cross-validation while varying the regularization parameter?



**Answer**


**Response segment 1**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:02:18](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=138s)

- **End:** [00:03:29](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=209s)

- **Addresses:** Four-fold cross-validation process.

- **Answer:** Run a polynomial ridge regression with degree 7 and vary the regularization parameter lambda from 10−4 to 1. Split the data into four parts, call the cross-validation function four times (using a different part for testing each time), and store the resulting train and test data for visualization.



**Answer status:** Fully answered



4. Bias-variance decomposition investigation
**Question**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:03:55](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=235s)

- **End:** [00:04:50](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=290s)

- **Question:** How to investigate the bias-variance decomposition by varying the polynomial degree?



**Answer**


**Response segment 1**




- **Speaker:** Praneeth (Presenter)

- **Start:** [00:03:58](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=238s)

- **End:** [00:04:50](https://www.youtube.com/watch?v=hNHGxXS-bSQ&t=290s)

- **Addresses:** Bias-variance investigation procedure.

- **Answer:** Vary the polynomial degree instead of lambda. Repeatedly call the cross-validation function to compute the mean of RMSE train and test errors. Run this 100 times using 100 different data splits to visualize how mean and variance change with the degree.



**Answer status:** Fully answered