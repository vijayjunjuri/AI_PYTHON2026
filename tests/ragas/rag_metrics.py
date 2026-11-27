'''

1. Context Precision: Measures the proportion of retrieved documents that are 
relevant to the query out of all the documents retrieved and it should match the claims
inside the expected_output.


Example:

Query: Does playwright support Java?


1. Playwright support java - 0.7
2. Installation guide for playwright - 0.2
3. Python and playwright tutorial - 0.3
4. Java also support selenium - 0.35
5. Playwright API documentation - 0.5


Useful context - 1,5
Non-useful context - 2,3,4

context precision = (1+useful retrieval document/total number of retrieved document)/2

(1+2/5)/2 - 1.4/2 - 0.7


2. Bring the laptop

Retrived documents:

1. Laptop
2. watch
3. bottle
4. bag
5. jacket










'''