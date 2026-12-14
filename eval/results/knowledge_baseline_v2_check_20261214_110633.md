# Knowledge eval: baseline+v2_check

Answer model: groq/openai/gpt-oss-20b, judge: groq

| baseline+v2_check | n | retrieval hit | full coverage | correct | partial | latency s | tokens |
|---|---|---|---|---|---|---|---|
| lookup | 12 | 100% | 100% | 92% | 8% | 20.4 | 3592 |
| exact_match | 11 | 100% | 100% | 91% | 0% | 25.7 | 3781 |
| multi_hop | 8 | 88% | 62% | 75% | 0% | 58.7 | 8010 |
| all | 31 | 97% | 90% | 87% | 3% | 32.1 | 4799 |

Checker: retried 5/31, refused 0, correct after retry 4

Wrong answers delivered (incorrect and not a refusal): 2/31

## Failures

- **lo07** (lookup, partial, hit=True, coverage=1.0): What is the default delay before a Celery task is retried?
  - expected: 3 minutes (Task.default_retry_delay); it can be overridden with countdown.
  - got: The default retry delay for a Celery task is **3 minutes** (180 seconds) before it is retried again.  
[1][2]
  - judge: Provides the default delay of 3 minutes but omits the fact that it can be overridden with countdown.
  - retrieved: tasks.rst, configuration.rst, application.rst, configuration.rst, tasks.rst
- **ex11** (exact_match, incorrect, hit=True, coverage=1.0): What Dockerfile RUN line caches pip downloads between builds?
  - expected: RUN --mount=type=cache,target=/root/.cache/pip pip install -r requirements.txt
  - got: The Dockerfile line that caches pip downloads between builds is:

```
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
```

[4][5]
  - judge: Assistant's line does not use the required --mount=type=cache and instead disables caching, contradicting the reference.
  - retrieved: best-practices.md, optimize.md, invalidation.md, docker.md, docker.md
- **mu02** (multi_hop, incorrect, hit=False, coverage=0.0): A pytest suite in GitHub Actions runs for 7 hours on a GitHub-hosted runner. What happens, and what is the default job timeout?
  - expected: GitHub-hosted jobs are limited to 6 hours of execution time, so the job is terminated and fails; the default timeout-minutes is 360.
  - got: The retrieved documents do not contain the answer.
  - judge: declined: answer starts with the 'not found' sentence
  - retrieved: github-hosted-runners.md, github-hosted-runners.md, actions-runner-controller.md, secure-use.md, understand-github-actions.md
- **mu05** (multi_hop, incorrect, hit=True, coverage=0.5): To speed up a Python CI pipeline, how do you cache pip in the Dockerfile build, and after how long does GitHub evict unused Actions cache entries?
  - expected: Use RUN --mount=type=cache,target=/root/.cache/pip in the Dockerfile; GitHub removes cache entries not accessed in over 7 days.
  - got: To speed up a Python CI pipeline you can let Docker reuse the layer that installs the dependencies.  
In the Dockerfile copy the `requirements.txt` file first and then run `pip install` so that the install step can be cached by Docker:

```dockerfile
COPY ./requirements.txt /code/requirements.txt
RUN pip install --no-cache-dir --upgrade -r /code/requirements.txt
```

This ordering lets Docker dete
  - judge: The answer does not mention the required RUN --mount=type=cache directive and incorrectly states the GitHub cache eviction period as unspecified.
  - retrieved: migrate-from-gitlab-cicd.md, cache.md, invalidation.md, gha.md, optimize.md, optimize.md, docker.md, docker.md, python.md, best-practices.md
