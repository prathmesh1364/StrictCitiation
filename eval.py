
import time

from rag_engine.retriever import retrieve_documents
from rag_engine.generator import generate_answer


TEST_QUESTIONS = [
    {
        "question": "GitLab strives to do what we promised to each other?",
        "answerable": True
    },
    {
        "question": "What are the responsibilities of an organization under AI guidelines?",
        "answerable": True
    },
    {
    "question": "What powers does RBI have for resolution of banking companies and NBFCs?",
    "answerable": True
    },
    {
        "question": "What is the purpose of the NIST AI Risk Management Framework?",
        "answerable": True
    },
    {
        "question": "What are the key principles of AI risk management?",
        "answerable": True
    },
    {
        "question": "What is the main purpose of the GitLab Code of Business Conduct?",
        "answerable": True
    },
    {
        "question": "What is the capital of Japan?",
        "answerable": False
    },
    {
        "question": "Who won the FIFA World Cup in 2022?",
        "answerable": False
    },
    {
        "question": "What is the current price of Bitcoin?",
        "answerable": False
    },
    {
        "question": "Who is the current president of the United States?",
        "answerable": False
    }
]


def run_evaluation():

    total = len(TEST_QUESTIONS)
    passed = 0

    with open("evaluation_results.txt", "w", encoding="utf-8") as log:

        for index, test in enumerate(TEST_QUESTIONS, start=1):

            question = test["question"]

            start_time = time.time()

            retrieved = retrieve_documents(question, top_k=5)

            answer = generate_answer(question, retrieved)

            latency = round(time.time() - start_time, 2)

            refused = (
                answer.strip()
                == "I cannot answer this based on the provided documents."
            )

            # Basic expected-behavior check
            success = (
                not refused if test["answerable"]
                else refused
            )

            if success:
                passed += 1

            log.write(f"\nTest {index}\n")
            log.write(f"Question: {question}\n")
            log.write(f"Expected answerable: {test['answerable']}\n")
            log.write("Retrieved sources:\n")

            for chunk in retrieved:
                log.write(
                    f"- {chunk['source']}, Page {chunk['page']}, "
                    f"Score: {chunk['score']:.4f}\n"
                )

            log.write(f"Answer: {answer}\n")
            log.write(f"Latency: {latency} seconds\n")
            log.write(f"Result: {'PASS' if success else 'FAIL'}\n")

            print(
                f"Test {index}/{total}: "
                f"{'PASS' if success else 'FAIL'} "
                f"({latency}s)"
            )

    print(f"\nEvaluation completed: {passed}/{total} passed")
    print("Results saved in evaluation_results.txt")


if __name__ == "__main__":
    run_evaluation()
