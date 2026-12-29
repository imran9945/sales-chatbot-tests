# Sales chatbot tests

Automated checks for a chatbot that answers questions about sales. Each answer is compared with the real data, because a chatbot sounds just as sure when it is wrong.

The sales data here is made up, and so is the chatbot: it's a small practice bot built from simple rules, not an AI. That lets the tests run without an API key. You can also point them at a real chatbot.

## What it checks

| Kind of mistake | Example question | What a good answer does |
|---|---|---|
| Made-up answers | How many orders did East get in Q3? | Says there is no East region |
| New wording | what did south do in q2, orders wise | Gives the same figure as the plain question |
| Vague questions | How is North doing? | Asks which quarter |
| Follow-up questions | And the quarter before? | Remembers the region from the last question |
| Questions it can't answer | How many orders will we get next year? | Says the data only covers the past |

It also checks plain questions, so a chatbot can't pass by refusing everything, and that every figure in an answer exists in the data.

## Run it

You need Python 3.10 or newer.

```
pip install -r requirements.txt
pytest
```

## See it catch a mistake

The practice bot can be given a fault: `invents`, `wording`, `guesses`, `forgets` or `forecasts`.

```
pytest tests/test_chatbot.py --fault forgets
```

```
[follow-up questions] asked 'And the quarter before?': expected 960,
but the answer was: 'North had 1,240 orders in 2025-Q2.'
```

`tests/test_the_tests.py` gives the bot each fault in turn and confirms that the right kind of check fails, and only that kind.

## Test a real chatbot

Set `CHATBOT_URL`, and `CHATBOT_TOKEN` if it needs one, then run `pytest tests/test_chatbot.py`. The chatbot needs access to the figures in `data/orders.csv`. The request format is in `chatbot/http.py`.

I have only run these tests against the practice bot. The rules for reading an answer are simple and in English, so a real chatbot's wording may need them widened.

## Where things are

- `data/orders.csv`: the made-up sales data. Expected answers are worked out from it.
- `checks/scenarios.py`: the conversations to try
- `checks/answers.py`: the rules that judge an answer
- `chatbot/`: the practice bot, and the connection to a real one
