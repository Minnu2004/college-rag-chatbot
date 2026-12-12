
# College FAQ Chatbot - Test Report

## Project Testing

| Test No. | Question | Expected Result | Actual Result | Status |
|---|---|---|---|---|
| 1 | What is the college name? | ABC College | ABC College | PASS |
| 2 | Where is the college located? | Hyderabad | Hyderabad | PASS |
| 3 | What courses are offered? | Undergraduate and postgraduate programs | Correct answer retrieved | PASS |
| 4 | What is the duration of MCA? | 2 years | 2 years | PASS |
| 5 | What is the admission process? | Official admission process | Correct answer retrieved | PASS |
| 6 | Does the college provide placements? | Yes, placement assistance is available | Correct answer retrieved | PASS |
| 7 | Does the college have a library? | Yes | Yes | PASS |
| 8 | Are computer labs available? | Yes | Yes | PASS |
| 9 | Does the college provide transportation? | Transportation facilities are available | Correct answer retrieved | PASS |
| 10 | Explain the college facilities | Library, laboratories and classrooms | Correct dataset information retrieved | PASS |

## Additional Out-of-Dataset Test

Question: Does the college have a swimming pool?

Expected Result:
I could not find this information in the provided dataset.

Actual Result: I could not find this information in the provided dataset.

Status: PASS

## Conclusion

The College FAQ Chatbot retrieves relevant information from the college dataset using Sentence Transformers and ChromaDB. Groq generates natural language answers using the retrieved context.
