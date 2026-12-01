Questions and Answers During the Video
1. Familiarity with FP32 format
**Question**




- **Speaker:** Shikhar Murty

- **Start:** [00:02:15](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=135s)

- **End:** [00:02:22](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=142s)

- **Question:** How many people here are familiar with this cartoon depiction of fp32?



**Answer**


**Response segment 1**




- **Speaker:** Audience

- **Start:** [00:02:22](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=142s)

- **End:** [00:02:24](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=144s)

- **Addresses:** 1

- **Answer:** Several attendees confirmed their familiarity by raising their hands.



**Answer status:** Fully answered



2. Potential issues with mixed precision
**Question**




- **Speaker:** Shikhar Murty

- **Start:** [00:07:21](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=441s)

- **End:** [00:07:27](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=447s)

- **Question:** Can someone tell me why this [maintaining master weights in FP32] is still problematic?



**Answer**


**Response segment 1**




- **Speaker:** Audience

- **Start:** [00:07:29](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=449s)

- **End:** [00:07:38](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=458s)

- **Addresses:** 2

- **Answer:** One attendee suggested that copying the 32-bit versions between the GPU and host could be very slow.



**Response segment 2**




- **Speaker:** Shikhar Murty

- **Start:** [00:07:41](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=461s)

- **End:** [00:08:11](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=491s)

- **Addresses:** 2

- **Answer:** He agreed that could be a problem for small networks, but noted you can often overlap I/O. He then introduced the second issue: gradients in FP16 are often so small that they get rounded to zero, causing the network to update incorrectly.



**Answer status:** Fully answered



3. How to solve the FP16 range problem
**Question**




- **Speaker:** Shikhar Murty

- **Start:** [00:10:51](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=651s)

- **End:** [00:10:59](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=659s)

- **Question:** The reason we have to do the scaling is because fp16 has a much smaller dynamic range compared to fp32. Because of that, fp16 cannot represent very small numbers. How do we solve this?



**Answer**


**Response segment 1**




- **Speaker:** Audience

- **Start:** [00:11:03](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=663s)

- **End:** [00:11:29](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=689s)

- **Addresses:** 3

- **Answer:** The audience member suggested sacrificing precision to have more bits for the range.



**Answer status:** Fully answered



4. Understanding BFloat16 precision vs range
**Question**




- **Speaker:** Audience

- **Start:** [00:12:31](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=751s)

- **End:** [00:12:36](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=756s)

- **Question:** Sorry, can you [explain] why having less precision but the same amount of exponent bits...



**Answer**


**Response segment 1**




- **Speaker:** Shikhar Murty

- **Start:** [00:12:36](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=756s)

- **End:** [00:12:41](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=761s)

- **Addresses:** 4

- **Answer:** He corrected himself, confirming that BFloat16 has the same number of exponent bits as FP32, which allows for the same dynamic range.



**Answer status:** Fully answered



5. Efficiency of sharded state
**Question**




- **Speaker:** Audience

- **Start:** [00:21:46](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1306s)

- **End:** [00:21:55](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1315s)

- **Question:** Is maintaining this and you're not merging them together in that way... what is what makes this more efficient?



**Answer**


**Response segment 1**




- **Speaker:** Shikhar Murty

- **Start:** [00:21:59](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1319s)

- **End:** [00:23:25](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1405s)

- **Addresses:** 5

- **Answer:** He explained that sharding the optimizer state reduces the amount of memory each individual GPU must maintain. While every GPU still holds the full model parameters, the optimizer state is split across them. Each GPU is only responsible for updating the parameters corresponding to its local shard of the optimizer state.



**Answer status:** Fully answered



6. Sharding model parameters
**Question**




- **Speaker:** Shikhar Murty

- **Start:** [00:28:09](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1689s)

- **End:** [00:28:18](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1698s)

- **Question:** I think someone sort of alluded to this in the audience early on... what happens if you shard even your model parameters?



**Answer**


**Response segment 1**




- **Speaker:** Shikhar Murty

- **Start:** [00:28:20](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1700s)

- **End:** [00:28:47](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=1727s)

- **Addresses:** 6

- **Answer:** He explained that if the model won't fit on a single GPU even with sharded optimizer states, you split the model parameters themselves across all GPUs. This is Zero Stage 3 (FSDP), which incurs more communication overhead than stages 1 and 2.



**Answer status:** Fully answered



7. Clarification on weight streaming
**Question**




- **Speaker:** Audience

- **Start:** [01:01:02](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3662s)

- **End:** [01:01:21](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3681s)

- **Question:** Just a clarification, when you mentioned you can throw away the weights that you don't need after each layer forward pass, but then when you compute backward pass, you stream them back in each time? Or do you sort of cache some or cache recent, or is there any caching going on, or do you throw them all away and stream them all back?



**Answer**


**Response segment 1**




- **Speaker:** Shikhar Murty

- **Start:** [01:01:22](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3682s)

- **End:** [01:02:13](https://www.youtube.com/watch?v=UVX7SYGCKkA&t=3733s)

- **Addresses:** 7

- **Answer:** He explained that while some caching might happen internally, the user experience is that they are thrown away to free up GPU VRAM. They are then streamed back for each layer during the backward pass, which underscores the importance of using an efficient sharding policy to manage communication overhead.



**Answer status:** Fully answered