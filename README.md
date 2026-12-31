# Poll App

![CI](https://github.com/Ram22nov/Poll_App/actions/workflows/ci.yml/badge.svg)

A small Django app: register, log in, vote once in each poll and see the results.

![A poll after voting](docs/poll.png)

## What it does

- Polls with three options, added at `/admin`.
- One vote per person and poll. A database constraint enforces this, so two requests at the same
  moment can't both count.
- Results show each option's votes and its share of the total.
- Only logged-in users can see polls or vote.

## Run it

Needs Python 3.10 or newer.

```bash
git clone https://github.com/Ram22nov/Poll_App.git
cd Poll_App
python -m venv .venv
source .venv/bin/activate            # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python manage.py migrate
python manage.py loaddata sample_polls
python manage.py createsuperuser     # to add your own polls at /admin
python manage.py runserver
```

Then open <http://localhost:8000>.

## Tests

```bash
python manage.py test
```

The 11 tests cover counting, double votes, unknown options, login rules and registration. GitHub
Actions runs them on every push.

## Layout

```
accounts/   register, log in, log out
home/       polls and votes: models, form, pages, sample polls
poll/       settings and URLs
```

## History

The first version is from July 2024. The December 2026 version adds the one-vote rule (before that,
people could vote as often as they liked), the missing migrations, tests and CI.

## License

[MIT](LICENSE)
