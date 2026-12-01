Questions and Answers During the Video
1. What happens to the shape after matrix multiplication?
**Question**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:08:40](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=520s)

- **End:** [00:08:53](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=533s)

- **Question:** We have a three by two tensor and a two by four tensor. What do we expect the shape to be when we multiply these two tensors?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:08:53](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=533s)

- **End:** [00:08:54](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=534s)

- **Addresses:** Question 1

- **Answer:** Three by four.



**Answer status:** Fully answered.



2. What happens if we index into the first element?
**Question**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:21:23](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1283s)

- **End:** [00:21:31](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1291s)

- **Question:** What will X bracket zero print out? What happens if we index into just the first element? What's the shape of this?



**Answer**


**Response segment 1**




- **Speaker:** Audience Member

- **Start:** [00:21:35](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1295s)

- **End:** [00:21:37](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1297s)

- **Addresses:** Question 2

- **Answer:** Two by two.



**Answer status:** Fully answered.



3. How do we compute the average over a tensor?
**Question**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:19:02](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1142s)

- **End:** [00:19:18](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1158s)

- **Question:** What would you do if now I told you instead of summing over this tensor I want you to compute the average? There's two different ways you could compute the average; you could compute the average across the rows or across the columns.



**Answer**


**Response segment 1**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:19:21](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1161s)

- **End:** [00:20:25](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1225s)

- **Addresses:** Question 3

- **Answer:** The speaker explains that to preserve the rows you need to sum over the first dimension (dim equals 1), and to preserve the columns you need to sum over the zeroth dimension (dim equals 0), providing examples of the resulting tensor shapes.



**Answer status:** Fully answered.



4. Why does the gradient accumulate instead of overwrite?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:31:42](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1902s)

- **End:** [00:31:47](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1907s)

- **Question:** If you have all of your tensors defined, then when you actually called dot backwards if it's a function of multiple variables it's going to compute all of those partials all of those gradients?



**Answer**


**Response segment 1**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:31:47](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1907s)

- **End:** [00:33:11](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=1991s)

- **Addresses:** Question 4

- **Answer:** The speaker clarifies that PyTorch stores the accumulated gradient at X because you generally want to accumulate gradients across all training examples that define your loss before performing an optimizer step.



**Answer status:** Fully answered.



5. What does the star indicate in tensor dimensions?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:38:32](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2312s)

- **End:** [00:38:56](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2336s)

- **Question:** Typically we think of the First Dimension as the batch Dimension... the star indicates that there can be an arbitrary number of dimensions. Is there a fixed number of Dimensions my input tensor can be?



**Answer**


**Response segment 1**




- **Speaker:** Drew Kaul (Presenter)

- **Start:** [00:38:56](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2336s)

- **End:** [00:39:31](https://www.youtube.com/watch?v=Uv0AIRr3ptg&t=2371s)

- **Addresses:** Question 5

- **Answer:** The speaker explains that in general there's no fixed number of dimensions your input tensor can have, as long as the last dimension matches the input dimension of the linear layer.



**Answer status:** Fully answered.