Questions and Answers During the Video
1. How can we check if an uploaded image is a human face?
**Question**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:06:46](https://www.youtube.com/watch?v=nhtXnypy5ek&t=406s)

- **End:** [00:07:01](https://www.youtube.com/watch?v=nhtXnypy5ek&t=421s)

- **Question:** How can we check if an uploaded image is actually an image of a person/human face?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:07:05](https://www.youtube.com/watch?v=nhtXnypy5ek&t=425s)

- **End:** [00:07:59](https://www.youtube.com/watch?v=nhtXnypy5ek&t=479s)

- **Addresses:** [00:06:46](https://www.youtube.com/watch?v=nhtXnypy5ek&t=406s)-[00:07:01](https://www.youtube.com/watch?v=nhtXnypy5ek&t=421s)

- **Answer:** Train a Variational Autoencoder (VAE) on a dataset of human faces. When a new image is uploaded, encode and decode it. If the model struggles to reconstruct the image (high reconstruction error), it is likely out of the training data distribution, indicating it is not a human face.



**Answer status:** Fully answered.



2. Why use a VAE instead of a CNN to distinguish between real and fake images?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:24:10](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1450s)

- **End:** [00:24:26](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1466s)

- **Question:** Why would you use a Variational Autoencoder (VAE) instead of a Convolutional Neural Network (CNN) to tell whether an image is fake or real?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:24:26](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1466s)

- **End:** [00:25:29](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1529s)

- **Addresses:** [00:24:10](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1450s)-[00:24:26](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1466s)

- **Answer:** To use a CNN, you would need a dataset containing both real and fake images (representing all potential non-face categories). With a VAE, you only need training data from the specific target category (human faces). The model learns to reconstruct valid faces, making it easier to identify images that fall outside that distribution without needing counter-examples.



**Answer status:** Fully answered.



3. How to avoid copyright infringement when generating customer data?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:25:31](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1531s)

- **End:** [00:26:00](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1560s)

- **Question:** How do I potentially avoid copyright infringement where I'm generating directly from customers' data, while still giving meaningful output at the end of the day?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:26:54](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1614s)

- **End:** [00:27:49](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1669s)

- **Addresses:** [00:25:31](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1531s)-[00:26:00](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1560s)

- **Answer:** Use a large pre-trained model and additionally train it or apply a constraint model to enforce rules on the output. After generating, you can run a model or check to ensure the output follows specific rules, such as copyright constraints.



**Answer status:** Fully answered.



4. What is the appropriate sample size for medical imaging with generative models?
**Question**




- **Speaker:** Vincent (Audience Member)

- **Start:** [00:27:50](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1670s)

- **End:** [00:28:38](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1718s)

- **Question:** For analysis or clinical decisions, if I have limited data (e.g., medical images for a disease), what is the sample size, and can I generate more images to help make better decisions?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:28:39](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1719s)

- **End:** [00:29:35](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1775s)

- **Addresses:** [00:27:50](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1670s)-[00:28:38](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1718s)

- **Answer:** There is no fixed answer, as it depends on the model. If you use a large generative model, it might just memorize the sample data. A good trade-off is to size the model appropriately for the dataset; if you have small data, reduce the model size so it cannot just memorize the data but instead learns the real latent structure and underlying properties.



**Answer status:** Fully answered.



5. How does a diffusion model differentiate between very similar images?
**Question**




- **Speaker:** Audience Member

- **Start:** [00:29:36](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1776s)

- **End:** [00:30:10](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1810s)

- **Question:** In a diffusion process, if you have two images that are very similar, how does the model know which way to go back from the noise?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:30:11](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1811s)

- **End:** [00:31:28](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1888s)

- **Addresses:** [00:29:36](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1776s)-[00:30:10](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1810s)

- **Answer:** The forward process depends on the application; if information is low, you control the noise added to keep the information. If images are already close enough, they might collapse into each other in the model's latent representation. It is normal to have difficulty distinguishing between nearly identical images; the model learns the most important features first, then learns more subtle differences between similar images later.



**Answer status:** Fully answered.



6. Can we use latent space arithmetic to generate images of endangered species?
**Question**




- **Speaker:** Rod Oswald (Audience Member)

- **Start:** [00:31:33](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1893s)

- **End:** [00:32:41](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1961s)

- **Question:** If we don't have images of a cheetah but we have images of a cat, do you think there is any trick (like latent space arithmetic) in the embedding space to generate images of cheetahs while we only learned the true distribution of cats?



**Answer**


**Response segment 1**




- **Speaker:** Exaucé Luweh Adjim Ngarti (Presenter)

- **Start:** [00:32:42](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1962s)

- **End:** [00:33:40](https://www.youtube.com/watch?v=nhtXnypy5ek&t=2020s)

- **Addresses:** [00:31:33](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1893s)-[00:32:41](https://www.youtube.com/watch?v=nhtXnypy5ek&t=1961s)

- **Answer:** Yes, since both are animals, you can use information from cats to describe cheetahs (e.g., number of legs). You can transform the distribution of cats to the distribution of cheetahs. For instance, in GANs, cycle-GAN techniques allow starting from a distribution you know (a prior or bias) that is closer to the target, rather than starting from full noise.



**Answer status:** Fully answered.