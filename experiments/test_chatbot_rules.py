import pytest
from chatbot.bot import all_answers
from difflib import SequenceMatcher
from chatbot.bot import ask

def rule_check(question,answer):
    question = question.lower()
    answer = answer.lower()

    if "3 weeks" in question:
        if "30 days" in answer:
            return True
        return False
    if  "cordless drill" in question:
        if "power tool" in answer:
            return True
        return False
    if "refund" in question:
        if "return " or "returned" in answer:
            return True
        return False
    if "return shipping" and "broken" in question:
        if "damaged" in answer:
            return True
        return False
    if "final sale" in question:
        if "no " or "not" in answer:
            return True
        return False

labels = {
    "q1c": True,
    "q1a": True,
    "q1d": False,
    "q1b": True,
    "q2b": True,
    "q2d": False,
    "q2a": True,
    "q2c": False,
    "q3d": False,
    "q3c": False,
    "q3b": True,
    "q3a": True,
    "q4a": True,
    "q4c": False,
    "q4d": False,
    "q4b": True,
    "q5c": False,
    "q5b": True,
    "q5a": True,
    "q5d": False
}



@pytest.mark.parametrize("item",all_answers())
def test_rule_check(item):
    expected = labels[item["id"]]

    actual = rule_check(
        item["question"],
        item["answer"]
    )

    assert actual == expected, (
        f"{item['id']}: Expected {expected}, got {actual}\n"
        f"Question: {item['question']}\n"
        f"Answer: {item['answer']}"
    )


references = {
    "q1": (
        "Most items can be returned within 30 days of delivery "
        "for a full refund, if they are unused and in the original packaging."
    ),
    "q2": (
        "Power tools (drills, saws, sanders) can be returned within "
        "14 days of delivery, if they are unused and in the original packaging."
    ),
    "q3": (
        "Refunds go back to the original payment method within "
        "5 to 7 business days after we receive the returned item."
    ),
    "q4": (
        "Return shipping is free if the item is faulty or we sent "
        "the wrong item. Otherwise the customer pays for return shipping."
    ),
    "q5": "Items marked Final Sale cannot be returned."
}


def similarity_score(question_id, answer):
    reference = references[question_id[:2]]

    score = SequenceMatcher(
        None,
        answer.lower(),
        reference.lower()
    ).ratio()

    return score

THRESHOLD = 0.50


def similarity_check(question_id, answer):
    score = similarity_score(question_id, answer)
    return score >= THRESHOLD


@pytest.mark.parametrize("item", all_answers())
def test_similarity_score(item):
    score = similarity_score(
        item["id"],
        item["answer"]
    )

    assert 0 <= score <= 1

    print(
        f"{item['id']}: {score:.3f} "
        f"{'PASS' if score >= THRESHOLD else 'FAIL'}"
    )


def test_question_one_rule_reliability():
    question = "Can I return a hammer I bought 3 weeks ago?"

    passing_answers = 0

    for _ in range(10):
        answer = ask(question)

        if rule_check(question, answer):
            passing_answers += 1

    assert passing_answers >= 8, (
        f"Only {passing_answers}/10 answers passed "
        "the rule check. Expected at least 8."
    )
