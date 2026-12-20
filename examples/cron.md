# Running on a schedule

```
*/30 * * * * cd /opt/feedback-form && .venv/bin/python app.py >> logs/run.log 2>&1
```
