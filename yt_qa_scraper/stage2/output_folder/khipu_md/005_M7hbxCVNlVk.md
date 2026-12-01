Questions and Answers During the Video
1. Why use video instead of images?
**Question**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:08:03](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=483s)

- **End:** [00:08:07](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=487s)

- **Question:** Can we just do things with images instead of going to video?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:08:08](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=488s)

- **End:** [00:09:17](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=557s)

- **Addresses:** 1

- **Answer:** Video allows for disambiguation that single frames cannot provide. Motion helps reveal high-level intentions, goals, and temporal evolution—such as distinguishing whether a tiger is attacking or playing, or if a person is packing or unpacking a suitcase—that are not visible in a single picture.



**Answer status:** Fully answered



2. Is hierarchical event organization important?
**Question**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:12:42](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=762s)

- **End:** [00:12:55](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=775s)

- **Question:** Is the hierarchical relation between events from shorter to longer time scales important for computer vision, or should we think of them as a flat organization?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:12:57](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=777s)

- **End:** [00:14:03](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=843s)

- **Addresses:** 2

- **Answer:** Yes, it is important. Psychology literature indicates that an explicit hierarchical structure is critical for human perception, building representations of the world, planning one's own actions, and memory. If computer vision systems are to have similar capabilities, they likely need the ability to reason about actions and events with a hierarchy.



**Answer status:** Fully answered



3. How to address video/event challenges in computer vision?
**Question**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:14:07](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=847s)

- **End:** [00:14:17](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=857s)

- **Question:** Do we need to make computer vision systems that have a similar ability to reason about actions and events with a hierarchy?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:14:17](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=857s)

- **End:** [00:15:04](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=904s)

- **Addresses:** 3

- **Answer:** Probably yes, if we want systems with capabilities similar to humans. This requires addressing two main challenges: how to represent this compositionality and how to deal with the continuity of events, given that the space of labels and event boundaries is very continuous.



**Answer status:** Fully answered



4. How to deal with compute resources in academic research?
**Question**




- **Speaker:** Audience member

- **Start:** [00:50:55](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3055s)

- **End:** [00:51:02](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3062s)

- **Question:** Could you comment on the amount of compute required to run some of the experiments and models?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:51:04](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3064s)

- **End:** [00:52:21](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3141s)

- **Addresses:** 4

- **Answer:** In academia, there is a constant struggle to have enough compute, but the speaker focuses on efficiency. By relying on pre-trained visual encoders and building models on top of those, research can remain scalable without needing to compete with large companies on massive-scale architecture searches. Most designs are intended to be runnable on a couple of GPUs.



**Answer status:** Fully answered



5. Is computer vision superior to human vision, or does it need inspiration from it?
**Question**




- **Speaker:** Audience member

- **Start:** [00:52:30](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3150s)

- **End:** [00:52:45](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3165s)

- **Question:** Do you believe that computer vision is now superior to human vision, or does it need inspiration from human vision?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:52:50](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3170s)

- **End:** [00:53:51](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3231s)

- **Addresses:** 5

- **Answer:** The human visual system remains the best system known. While we don't necessarily need to replicate the brain—much like building airplanes doesn't require doing exactly what birds do—we can be inspired by the capabilities of human vision, such as hierarchical organization, to build more efficient computer vision systems.



**Answer status:** Fully answered



6. How can a supervised system monitor a task, and does it get confused by skipped steps?
**Question**




- **Speaker:** Audience member

- **Start:** [00:53:56](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3236s)

- **End:** [00:54:18](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3258s)

- **Question:** Once a sequence of tasks is known, can the system monitor a person or robot, and how easily does it get confused if steps are skipped or done in a different order?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:54:18](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3258s)

- **End:** [00:55:18](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3318s)

- **Addresses:** 6

- **Answer:** It is possible to use such knowledge for feedback, as in the proposed 'virtual coaches.' Knowing that a step was skipped is generally easier than assessing the quality of a specific action (e.g., how well a sauce is mixed). The current models focus on high-level task structure rather than low-level motor skill assessment, but there is potential for both.



**Answer status:** Fully answered



7. How to incorporate top-down feedback into bottom-up models?
**Question**




- **Speaker:** Alvaro (Audience member)

- **Start:** [00:55:22](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3322s)

- **End:** [00:56:10](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3370s)

- **Question:** Since humans use top-down reasoning to predict future events in a video, and your models are mostly bottom-up, do you think it is important to add top-down feedback to these models?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:56:11](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3371s)

- **End:** [00:57:37](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3457s)

- **Addresses:** 7

- **Answer:** Yes, anticipation at multiple levels of abstraction is key for applications like robotics and self-driving cars. While current models are mostly observation-based, they could be improved by using prior knowledge (like a written recipe) in conjunction with video observation to better define structure. This is an area requiring more exploration.



**Answer status:** Fully answered



8. How does the model handle variation in human descriptions?
**Question**




- **Speaker:** Audience member

- **Start:** [00:57:43](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3463s)

- **End:** [00:58:08](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3488s)

- **Question:** Human descriptions of video vary greatly in terms of nouns and order; when you use language to search for words, how does the model handle these variations?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:58:11](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3491s)

- **End:** [00:59:23](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3563s)

- **Addresses:** 8

- **Answer:** The current model uses a parse tree of the input sentence to structure itself. Although words imply a certain order, it is not strictly followed by the model, providing some robustness to different phrasings. However, the structure is still potentially suboptimal, and there is room to improve by incorporating more flexible ways of saying the same thing.



**Answer status:** Partially answered



9. How to ensure boundaries when cutting videos into clips?
**Question**




- **Speaker:** Virtual audience member

- **Start:** [00:59:41](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3581s)

- **End:** [00:59:51](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3591s)

- **Question:** When cutting videos into short clips, how do you ensure you are not cutting into the middle of an action, and how do you choose when/how much to cut?



**Answer**


**Response segment 1**




- **Speaker:** Juan Carlos Niebles

- **Start:** [00:59:53](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3593s)

- **End:** [01:00:57](https://www.youtube.com/watch?v=M7hbxCVNlVk&t=3657s)

- **Addresses:** 9

- **Answer:** Through training on many examples, the model builds an internal expectation of how actions typically start and end. It learns to recognize those temporal boundaries. However, the action detection component currently lacks explicit, high-level knowledge of the structure, which is why incorporating such structure (as discussed later in the talk) is important for achieving higher robustness.



**Answer status:** Fully answered