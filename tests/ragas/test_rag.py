'''

Input
ouput
retrieval context
TestCase - EvaluationDataset
Metrics
Evaluator

ChatOpenAI - llm
Embedding Model

'''
import sys
import types

# Create a stub module for the missing vertexai path
if "langchain_community.chat_models.vertexai" not in sys.modules:
    dummy_module = types.ModuleType("langchain_community.chat_models.vertexai")
    dummy_module.ChatVertexAI = type("ChatVertexAI", (object,), {})
    sys.modules["langchain_community.chat_models.vertexai"] = dummy_module



import allure
from ragas import evaluate
from ragas.metrics import context_precision, context_recall, faithfulness
from ragas.dataset_schema import SingleTurnSample, EvaluationDataset
from langchain_openai import ChatOpenAI, OpenAIEmbeddings
from app.banking_chatbot import chatbot

@allure.feature("Rag pipeline test")
@allure.epic("Precision and Recall testing")
@allure.title("Rag Test")
@allure.description("Validates whether the retrieval system is working properly")
def test_rag_metrics():

    # query
    # output
    # Test Case - DataSet
        # query
        # output
        # retrieval_contexts
        # reference - Expected output or ground truth
    # metrics - EvaluationDataset, SingleTurnSample
    #evalute

    retrieval_context = [
        "Unauthorised transaction must be reported to the bank",
        "Customer should contact their bank's customer support.",
        "Customer should promptly notify the banks fraud department",
        "Stolen card must be blocked immediately by contacting bank",
    ]

    expected_output = "Block your card/account and Report the unauthorised transaction to your bank through its official customer support and call to prime minister"

    query = "What should I do when there is an unauthorised transaction in my account?"
    output = chatbot(query)
    print(output)

    allure.attach(query, name = "Chatbot Query", attachment_type=allure.attachment_type.TEXT)
    allure.attach(output, name = "Chatbot Response", attachment_type=allure.attachment_type.TEXT)
    allure.attach(str(retrieval_context), name = "Context", attachment_type=allure.attachment_type.TEXT)

    test_case = EvaluationDataset(
        samples= [
            SingleTurnSample(
                user_input=query,
                response=output,
                retrieved_contexts=retrieval_context,
                reference=expected_output,
            )
        ]
    )

    llm = ChatOpenAI(model="gpt-4o-mini")
    embedding = OpenAIEmbeddings(model="text-embedding-3-small" )


    result = evaluate(
        dataset=test_case,
        metrics=[
            context_precision,
            context_recall,
            faithfulness
        ],
        llm=llm,
        embeddings=embedding
    )

    allure.attach(str(result), name = "Evaluation Result", attachment_type=allure.attachment_type.TEXT)


    print(result)

    scores = dict(result.scores[0])

    precision = scores['context_precision']
    recall = scores['context_recall']
    faith  =  scores['faithfulness']

    assert float(precision) >= 0.7
    assert float(recall) >= 0.7
    assert float(faith) >= 0.7



# {'context_precision': 0.8333, 'context_recall': 1.0000, 'faithfulness': 0.7500}



 