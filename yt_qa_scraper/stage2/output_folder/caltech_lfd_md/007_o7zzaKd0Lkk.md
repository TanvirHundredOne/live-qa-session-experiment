Questions and Answers During the Video
1. Why name it validation?
**Question**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:04:05](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=245s)

- **End:** [00:04:13](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=253s)

- **Question:** Why did we call it validation in the first place? It looks exactly like the test set that we looked at before.



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:24:05](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=1445s)

- **End:** [00:24:17](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=1457s)

- **Addresses:** Question 1

- **Answer:** We call it validation because we use it to make choices, as opposed to a test set which is for pure assessment.



**Answer status:** Fully answered.



2. Is the validation error biased?
**Question**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:36:20](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=2180s)

- **End:** [00:36:42](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=2202s)

- **Question:** Since we selected a particular model based on the validation set, how does this affect our estimate of the out-of-sample error?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:36:42](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=2202s)

- **End:** [00:37:00](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=2220s)

- **Addresses:** Question 2

- **Answer:** The estimate is no longer reliable because it is now biased; it looks optimistic because by choice, it has a good performance, not because it has an inherently good performance.



**Answer status:** Fully answered.



3. Can we have a small and large validation set?
**Question**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:51:29](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=3089s)

- **End:** [00:51:34](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=3094s)

- **Question:** Can we have K [the size of the validation set] to be both small and large?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [00:51:34](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=3094s)

- **End:** [00:52:13](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=3133s)

- **Addresses:** Question 3

- **Answer:** Yes, by using cross-validation, specifically leave-one-out cross-validation, we can use nearly the full data set for training while still maintaining a robust estimate.



**Answer status:** Fully answered.



4. Why does model choice not count as data snooping?
**Question**




- **Speaker:** Audience member

- **Start:** [01:09:47](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4187s)

- **End:** [01:09:56](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4196s)

- **Question:** Can you clarify why model choice by validation doesn't count as data snooping?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:09:58](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4198s)

- **End:** [01:10:44](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4244s)

- **Addresses:** Question 4

- **Answer:** It doesn't count because it is accounted for; the validation set is patently out-of-sample, and when making the choice, we ensure the discrepancy between in-sample and out-of-sample on the validation set is very little, whereas data snooping involves using data to make choices without paying or accounting for it.



**Answer status:** Fully answered.



5. What does doing 10-fold cross-validation 10 times add?
**Question**




- **Speaker:** Audience member

- **Start:** [01:11:06](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4266s)

- **End:** [01:11:15](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4275s)

- **Question:** Some people recommend using 10-fold cross-validation 10 times. What does that add?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:11:21](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4281s)

- **End:** [01:12:37](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4357s)

- **Addresses:** Question 5

- **Answer:** The regime described inherently uses it 10 times, but the question seems to refer to repeating the process with different random subset selections. There are variations like this, and one can do an analysis for them as well.



**Answer status:** Fully answered.



6. Is there a rule for separating training, validation, and test data?
**Question**




- **Speaker:** Audience member

- **Start:** [01:12:38](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4358s)

- **End:** [01:12:43](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4363s)

- **Question:** Is there any rule for separating data among training, validation, and test?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:12:44](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4364s)

- **End:** [01:12:56](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4376s)

- **Addresses:** Question 6

- **Answer:** Random is the only trustworthy thing because using judgment may introduce a sampling bias.



**Answer status:** Fully answered.



7. How can validation update a model in time-evolving systems?
**Question**




- **Speaker:** Audience member

- **Start:** [01:15:37](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4537s)

- **End:** [01:15:47](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4547s)

- **Question:** In the case where the data depends on time evolution, how can validation update the model or is it used for that or not?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:15:48](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4548s)

- **End:** [01:16:45](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4605s)

- **Addresses:** Question 7

- **Answer:** Yes, validation makes a principled choice; if you have time series, you can make model selection based on validation to know which model works at a particular time given some conditions.



**Answer status:** Fully answered.



8. Can you quantify why cross-validation is better than regular validation?
**Question**




- **Speaker:** Audience member

- **Start:** [01:16:47](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4607s)

- **End:** [01:16:56](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4616s)

- **Question:** When with cross-validation there's still some bias, can you quantify why is it better than just regular validation?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:16:58](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4618s)

- **End:** [01:18:10](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4690s)

- **Addresses:** Question 8

- **Answer:** Cross-validation minimizes the error bar, which makes the estimate less vulnerable to bias compared to the swinging estimate of regular validation; it allows you to use a lot of examples to validate while using a lot of examples to train.



**Answer status:** Fully answered.



9. Is it possible for a dataset to be too large for cross-validation?
**Question**




- **Speaker:** Audience member

- **Start:** [01:18:59](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4739s)

- **End:** [01:19:17](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4757s)

- **Question:** It seems that cross-validation is a method to deal with the limited size of the data set. So is it possible in practice that we have a data set so large that cross-validation is not needed or not beneficial or do people do it all the time?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:19:18](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4758s)

- **End:** [01:20:07](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4807s)

- **Addresses:** Question 9

- **Answer:** In principle it is possible, but even in cases like the Netflix prize with 100 million points, the number of points coming from the same distribution as the out-of-sample was much smaller, making cross-validation necessary.



**Answer status:** Fully answered.



10. Should you resample to enlarge a small dataset?
**Question**




- **Speaker:** Audience member

- **Start:** [01:21:57](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4917s)

- **End:** [01:22:08](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4928s)

- **Question:** When there are few points and the cross-validation is going to be done, is it a good idea to resample to enlarge the current sample or not really?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:22:09](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4929s)

- **End:** [01:23:07](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4987s)

- **Addresses:** Question 10

- **Answer:** I don't have experience indicating one will win over the other, but 10-fold cross-validation is a standard that has stood the test of time.



**Answer status:** Fully answered.



11. Does cross-validation become a problem with class imbalance?
**Question**




- **Speaker:** Audience member

- **Start:** [01:23:09](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4989s)

- **End:** [01:23:14](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4994s)

- **Question:** When there is a big class size imbalance does cross-validation become a problem?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:23:14](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=4994s)

- **End:** [01:23:55](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=5035s)

- **Addresses:** Question 11

- **Answer:** There are certain things that need to be taken into consideration, like balancing classes to avoid the algorithm going for an all-plus-one solution, but cross-validation is not as strong a component for solving this as other balancing techniques.



**Answer status:** Fully answered.



12. How does bias behave when increasing the number of points left out?
**Question**




- **Speaker:** Audience member

- **Start:** [01:23:57](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=5037s)

- **End:** [01:24:10](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=5050s)

- **Question:** How does the bias behave when we increase the number of points that we leave out [size of the fold]?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Yaser Abu-Mostafa)

- **Start:** [01:24:12](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=5052s)

- **End:** [01:25:48](https://www.youtube.com/watch?v=o7zzaKd0Lkk&t=5148s)

- **Addresses:** Question 12

- **Answer:** The total number of points going into the summation remains constant so it doesn't change, but the error bar gives you an indication of vulnerability to bias; as long as you take every example to appear in the cross-validation estimate exactly once, the fold size is a variation that requires detailed analysis of correlations.



**Answer status:** Fully answered.