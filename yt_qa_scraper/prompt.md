

# Comprehensive Question and Answer Index with Precise Timestamps

Analyze the entire video from beginning to end. Identify **every question, information-seeking request, and meaningful rhetorical question**, together with its corresponding answer or response.

Produce a chronological, structured index that allows each question and its corresponding answer segments to be independently located and extracted from the video.

This is NOT a general video summary.

## 1. Identify every question

Include:

- Direct questions asked by audience members.
- Questions asked by the presenter or other speakers.
- Indirect questions and requests for explanations, opinions, or information.
- Multi-part questions containing several related inquiries.
- Follow-up questions and clarification requests.
- Rhetorical questions that introduce a meaningful topic or discussion.

Do not omit questions simply because they are brief, informal, embedded in a longer statement, or do not end with a question mark.

**Distinguish between a question and a compound question:**

- If a speaker asks several related things in one continuous speaking turn, treat them as one compound question.
- If a speaker asks distinct questions in separate speaking turns, create separate entries.
- If a speaker asks a follow-up question, create a separate entry.
- Preserve all meaningful parts of compound questions. Do not reduce them to an overly simplified title.

A request such as "Explain how you developed this idea" counts as an information-seeking question even though it is grammatically an instruction.

## 2. Identify precise question boundaries

For every question, identify:

- **Question Start:** The exact timestamp when the speaker begins the question.
- **Question End:** The exact timestamp when the speaker finishes the question.
- **Duration:** The difference between the start and end timestamps.

The timestamps must cover the entire question, including all its constituent sentences and related requests.

Do not include unrelated statements or unnecessary silence.

## 3. Identify and associate corresponding answers

For each question, locate the actual response or responses addressing it.

An answer does not necessarily begin immediately after the question.

It may:

- Come from the presenter, an audience member, or another speaker.
- Begin after a pause or intervening discussion.
- Consist of several separate contributions from different speakers.
- Include explanations, examples, demonstrations, and clarifications.
- Be interrupted by another question or discussion.

**Never assume that the next statement after a question is its answer.**

Determine whether a response actually addresses the question by examining its content and the surrounding discussion.

### Answer segmentation rules

1. Identify the beginning and ending of each meaningful response segment.
2. If multiple speakers contribute to an answer, identify each speaker and their individual response range.
3. If an answer is interrupted by a follow-up question, separate the response segments appropriately.
4. Do not extend an answer into unrelated discussion or the next topic.
5. If the speaker answers only part of a compound question, indicate which parts were answered and which were not.
6. If no answer is provided, explicitly state `No answer found`.
7. If a response is ambiguous or only partially relevant, indicate that rather than presenting it as a complete answer.

### Shared answers

A single response may address multiple questions, particularly when someone asks several consecutive questions.

In such cases:

- You may associate the same answer segment with multiple questions.
- Do not artificially split one continuous response into separate answer ranges.
- Identify that the response is shared.
- Explain which parts of the response address each question.
- Do not duplicate the same response as though it were two independent answers.

However, **never reuse an answer range across multiple questions merely because the questions concern the same subject.** There must be an actual connection between the response and each question.

### Distinguish answers from reactions

Not every response following a question is an answer.

Examples of statements that should not automatically be classified as answers:

- Acknowledgements or expressions of agreement.
- General reactions or comments.
- Statements that the idea is interesting or promising.
- Introductions to a subsequent discussion.
- Invitations to discuss something later without actually answering the question.

If someone reacts to a question without answering it, classify the response accurately and indicate that the question remains unanswered.

## 4. Timestamp precision

For both questions and answers, identify:

- Start timestamp.
- End timestamp.
- Duration.

Use `MM:SS` or `HH:MM:SS`, as appropriate.

Timestamps must correspond to the actual spoken content in the video.

Important requirements:

- Use the beginning of the actual speech, not the beginning of the surrounding discussion.
- Use the end of the actual speech, not the beginning of the next topic.
- Exclude unnecessary silence and unrelated speech.
- Do not estimate or fabricate timestamps.
- If the exact boundary cannot be determined, mark it `Uncertain`.
- Do not present approximate timestamps as exact.

Duration must be calculated from the start and end timestamps.

## 5. Speaker identification

Identify the speaker whenever their identity or role is apparent.

Use the following information where available:

- Name.
- Role (Presenter, Audience member, Research team, etc.).
- Team or organization, if relevant.

If identity is unclear, use `Unknown speaker`.

Identify question speakers and answer speakers independently.

Do not assume that the person asking a question is also the person answering it.

## 6. Faithful reconstruction

For each question:

- Provide a concise but faithful reconstruction.
- Preserve the original intent.
- Include all meaningful parts of compound questions.
- Do not invent details.

For each answer:

- Summarize only what the speaker actually says.
- Preserve important explanations, examples, and qualifications.
- Do not introduce information that is not present in the video.
- Do not turn an incomplete response into a definitive answer.`

Convert timestamps into total seconds.

## 8. Chronological ordering

- Sort all entries by question start time.
- Do not group questions by topic.
- Do not merge separate questions.
- Preserve the original sequence of the discussion.
- Follow-up questions must have their own entries.
- A question revisited later must be recorded separately.

## 9. Output format

Return results exclusively in the following Markdown structure.

# Questions and Answers During the Video

## 1. [Short descriptive title]

**Question**

- **Speaker:** 
- **Start:** `HH:MM:SS`
- **End:** `HH:MM:SS`
- **Question:** 

**Answer**

**Response segment 1**
- **Speaker:** 
- **Start:** `HH:MM:SS`
- **End:** `HH:MM:SS`
- **Addresses:** 
- **Answer:** 

**Response segment 2 (if applicable)**
- **Speaker:** 
- **Start:** `HH:MM:SS`
- **End:** `HH:MM:SS`
- **Addresses:** 
- **Answer:** 

**Answer status:** Fully answered / Partially answered / No answer found / Reaction only / Uncertain.

---

Continue numbering sequentially until the end of the video.

### Additional output rules

- Include only response segments that meaningfully relate to the question.
- If several speakers answer, provide separate response segments.
- If multiple questions share an answer, explicitly indicate `Shared response` and identify the related question numbers.
- If no answer is found, retain the Answer section and explicitly state `No answer found`.
- If an answer is incomplete, identify what remains unanswered.
- If a response is only a reaction, do not misrepresent it as an answer.
- Do not create empty or fabricated response segments.

## 10. Final verification

Before producing the final output, review the entire video and verify:

1. Every meaningful question and information-seeking request has been captured.
2. Compound questions have not lost any important constituent parts.
3. Question start and end timestamps cover the complete speaking turn.
4. Answer segments actually address their associated questions.
5. Multiple speakers have been correctly distinguished.
6. Shared answers have been identified without artificial duplication.
7. No answer has been extended into unrelated discussion.
8. No question has been assigned an answer simply because it was the next statement.
9. All entries are in chronological order.
10. All timestamps, durations, and YouTube links are internally consistent.

Prioritize completeness, accurate question-answer association, and precise segment boundaries over brevity.

Do not write an introduction, general video summary, thematic grouping, or conclusion.

Analyze the entire video from beginning to end.
