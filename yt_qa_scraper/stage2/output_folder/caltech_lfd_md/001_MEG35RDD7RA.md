Questions and Answers During the Video
1. Criteria for machine learning
**Question**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:00:27](https://www.youtube.com/watch?v=MEG35RDD7RA&t=27s)

- **End:** [00:00:32](https://www.youtube.com/watch?v=MEG35RDD7RA&t=32s)

- **Question:** If you have an application in your domain, how do you wonder if machine learning is the right technique for it?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:00:32](https://www.youtube.com/watch?v=MEG35RDD7RA&t=32s)

- **End:** [00:01:51](https://www.youtube.com/watch?v=MEG35RDD7RA&t=111s)

- **Addresses:** Criteria for machine learning

- **Answer:** There are three criteria to check: (1) Is there a pattern we can learn? (2) Can we pin the pattern down mathematically? (If not, we use machine learning). (3) Do we have data that represents that pattern?



**Answer status:** Fully answered



2. Is learning feasible for unknown functions?
**Question**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:07:00](https://www.youtube.com/watch?v=MEG35RDD7RA&t=420s)

- **End:** [00:07:04](https://www.youtube.com/watch?v=MEG35RDD7RA&t=424s)

- **Question:** Can we actually learn an unknown function really?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:07:14](https://www.youtube.com/watch?v=MEG35RDD7RA&t=434s)

- **End:** [00:07:55](https://www.youtube.com/watch?v=MEG35RDD7RA&t=475s)

- **Addresses:** Is learning feasible for unknown functions?

- **Answer:** It seems impossible because you are only given a finite data set and the function could behave any way it wants outside that set.



**Answer status:** Fully answered



3. Does sample frequency tell us anything about the bin frequency?
**Question**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:12:39](https://www.youtube.com/watch?v=MEG35RDD7RA&t=759s)

- **End:** [00:12:51](https://www.youtube.com/watch?v=MEG35RDD7RA&t=771s)

- **Question:** Does new, which is the sample frequency, tell us anything about mu, which is the actual frequency in the bin that we are interested in knowing?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:12:55](https://www.youtube.com/watch?v=MEG35RDD7RA&t=775s)

- **End:** [00:13:38](https://www.youtube.com/watch?v=MEG35RDD7RA&t=818s)

- **Addresses:** Does sample frequency tell us anything about the bin frequency?

- **Answer:** The short answer is no, because the sample can be mostly green while the bin is mostly red; you don't know anything about the marbles you did not pick.



**Response segment 2**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:13:42](https://www.youtube.com/watch?v=MEG35RDD7RA&t=822s)

- **End:** [00:14:14](https://www.youtube.com/watch?v=MEG35RDD7RA&t=854s)

- **Addresses:** Does sample frequency tell us anything about the bin frequency?

- **Answer:** The long answer is yes, because if the sample is big enough, the sample frequency will be close to the actual frequency in the bin.



**Answer status:** Fully answered



4. Why doesn't Hoeffding's inequality apply to multiple bins?
**Question**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:43:28](https://www.youtube.com/watch?v=MEG35RDD7RA&t=2608s)

- **End:** [00:43:30](https://www.youtube.com/watch?v=MEG35RDD7RA&t=2610s)

- **Question:** Why doesn't Hoeffding's inequality apply to multiple bins?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:43:31](https://www.youtube.com/watch?v=MEG35RDD7RA&t=2611s)

- **End:** [00:47:50](https://www.youtube.com/watch?v=MEG35RDD7RA&t=2870s)

- **Addresses:** Why doesn't Hoeffding's inequality apply to multiple bins?

- **Answer:** Hoeffding's inequality applies to a single experiment, but if you have many hypotheses and test them, you can accidentally get a biased sample just by chance. If you do it often enough, you end up with an extremely high probability that something bad happens somewhere.



**Answer status:** Fully answered



5. What happens when Hoeffding's inequality gives a trivial bound?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [00:57:38](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3458s)

- **End:** [00:57:42](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3462s)

- **Question:** What happens when the Hoeffding inequality gives you something trivial like less than two?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:57:43](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3463s)

- **End:** [00:58:31](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3511s)

- **Addresses:** What happens when Hoeffding's inequality gives a trivial bound?

- **Answer:** It means either the resources of the examples you have are not sufficient to guarantee any generalization, or your tolerance is too stringent. You need a certain amount of respondents in order for the right hand side to start becoming interesting.



**Answer status:** Fully answered



6. Are sets of weights in Perceptron considered a new M?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [00:58:32](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3512s)

- **End:** [00:58:43](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3523s)

- **Question:** Would each set of W's be considered a new M?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [00:58:44](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3524s)

- **End:** [00:59:31](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3571s)

- **Addresses:** Are sets of weights in Perceptron considered a new M?

- **Answer:** Every learning model of interest has an infinite number of hypotheses. We will eventually deal with infinite hypothesis sets by describing them with an abstract quantity that is finite.



**Answer status:** Fully answered



7. Could you go over the implication of new equals mu again?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [00:59:55](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3595s)

- **End:** [01:00:00](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3600s)

- **Question:** Could you go over again in slide six of the implication of new equals mu and vice versa?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:00:04](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3604s)

- **End:** [01:02:06](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3726s)

- **Addresses:** Implication of new equals mu

- **Answer:** In statistics, you use the effect (sample) to infer the cause (probability/bin). In machine learning, we use the bin as the cause that results in the sample. We are using the inequality in reverse, but because it is symmetric, we can say that if we have a sample, the mu that gave rise to it must be the same as the new we observed.



**Answer status:** Fully answered



8. Does a more complicated model correspond to a larger number of H's?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:02:12](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3732s)

- **End:** [01:02:23](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3743s)

- **Question:** A more complicated model corresponds to a larger number of H's. Does each H equal a model?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:02:24](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3744s)

- **End:** [01:03:19](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3799s)

- **Addresses:** Model vs Hypothesis set

- **Answer:** H is a hypothesis (a function); the model is the set of all hypotheses you are allowed to visit. It is not clear that the number of hypotheses is the only measure of complexity.



**Answer status:** Fully answered



9. How do you pick the final hypothesis G?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:03:20](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3800s)

- **End:** [01:03:23](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3803s)

- **Question:** How do you pick G?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:03:23](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3803s)

- **End:** [01:04:09](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3849s)

- **Addresses:** How do you pick the final hypothesis G?

- **Answer:** You pick G by applying a learning algorithm (like the perceptron learning algorithm) on the data within your hypothesis set. G is just a name for the final hypothesis chosen.



**Answer status:** Fully answered



10. How to extend the equation for valid ranges of responses?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:04:10](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3850s)

- **End:** [01:04:20](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3860s)

- **Question:** How would you extend the equation to support an output that is a valid range of responses and not a binary response?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:04:21](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3861s)

- **End:** [01:06:00](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3960s)

- **Addresses:** Extension of Hoeffding to non-binary outputs

- **Answer:** You can take the expected value versus the sample average; it is not a different animal, but a special case. You would need technical modifications, primarily accounting for the variance of the variable.



**Answer status:** Fully answered



11. Why are there multiple bins?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:06:12](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3972s)

- **End:** [01:06:17](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3977s)

- **Question:** Why are there multiple bins?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:06:18](https://www.youtube.com/watch?v=MEG35RDD7RA&t=3978s)

- **End:** [01:07:45](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4065s)

- **Addresses:** Why are there multiple bins?

- **Answer:** The bin was a conceptual tool. A single bin corresponds to verification (one hypothesis). For actual learning, you need multiple hypotheses, and because the color of the marbles depends on the hypothesis, you need multiple bins to represent the choice between them.



**Answer status:** Fully answered



12. Resolve the relationship between probability and the big H?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:07:47](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4067s)

- **End:** [01:07:55](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4075s)

- **Question:** Can you resolve the relationship between the probability and the big H?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:07:57](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4077s)

- **End:** [01:09:12](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4152s)

- **Addresses:** Probability on X vs H

- **Answer:** The only probability distribution we put is on the input space X. The hypothesis set H is left as a fixed set. We don't put a probability distribution on H in the approach followed in this course.



**Answer status:** Fully answered



13. What do we do when there are many possible hypotheses that satisfy the criterion?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:09:13](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4153s)

- **End:** [01:09:27](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4167s)

- **Question:** What do we do when there are many possible hypotheses which will satisfy my criterion?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:09:28](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4168s)

- **End:** [01:10:22](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4222s)

- **Addresses:** Many solutions with zero error

- **Answer:** The algorithm will choose one for you. In terms of generalization, they are equivalent. We will discuss later (with Support Vector Machines) if there is a way to prefer one that generalizes better.



**Answer status:** Fully answered



14. Does the inequality hold for any G even if it is not optimal?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:10:23](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4223s)

- **End:** [01:10:33](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4233s)

- **Question:** Does the inequality hold for any G even if G is not optimal?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:10:34](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4234s)

- **End:** [01:12:51](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4371s)

- **Addresses:** Does the inequality hold for any G?

- **Answer:** Yes, the generalization bound applies to every hypothesis in the set because we use a union bound to cover the worst-case scenario. Even if G is just the result of a process, the bound guarantees it will perform fine.



**Answer status:** Fully answered



15. The punchline of the Hoeffding proof
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:13:06](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4386s)

- **End:** [01:13:17](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4397s)

- **Question:** Can you explain the punch line of how the Hoeffding proof shows that learning is feasible?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:13:17](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4397s)

- **End:** [01:14:28](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4468s)

- **Addresses:** Feasibility of learning vs verification

- **Answer:** Hoeffding shows verification is feasible for one hypothesis. For learning, we need the modified Hoeffding inequality that considers M hypotheses simultaneously. It is looser, but it allows for learning.



**Answer status:** Fully answered



16. Can the bin correspond to the entire population?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:14:29](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4469s)

- **End:** [01:14:32](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4472s)

- **Question:** Can it be said that the bin corresponds to the entire population?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:14:33](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4473s)

- **End:** [01:15:16](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4516s)

- **Addresses:** What does the bin correspond to?

- **Answer:** The bin corresponds to the entire input space/population. The coloring happens only when we pick a hypothesis, but the bin itself is the population.



**Answer status:** Fully answered



17. Is there a relation between Hoeffding inequality and P-values in statistics?
**Question**




- **Speaker:** Unknown speaker (Q&A)

- **Start:** [01:15:17](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4517s)

- **End:** [01:15:23](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4523s)

- **Question:** Is there a relation between the Hoeffding inequality and the P-values in statistics?



**Answer**


**Response segment 1**




- **Speaker:** Presenter (Professor Yaser Abu-Mostafa)

- **Start:** [01:15:24](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4524s)

- **End:** [01:16:29](https://www.youtube.com/watch?v=MEG35RDD7RA&t=4589s)

- **Addresses:** Hoeffding vs P-values

- **Answer:** Yes, there is a large body of work on this. However, we only borrowed one specific piece (Hoeffding's inequality) as a utility, and we want to focus on that specific formula to reach the VC dimension.



**Answer status:** Fully answered