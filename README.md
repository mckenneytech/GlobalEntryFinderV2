# Global Entry Finder

Global Entry interview slots are often booked out for months, but cancellations open up all the time.
This service watches the enrollment centers you choose and texts you when an appointment opens up.

## How it works

- **API** (`app/`): a Flask app that stores users and enrollment centers in MongoDB and looks up the next
  open appointment from the Trusted Traveler Program scheduler.
  Results are cached for a few minutes so several users watching one location don't each trigger a request.
- **Clock** (`clock.py`): a scheduled job that checks each user's locations and sends a text through Twilio.
  Users can set a latest date, so they only hear about appointments that are early enough to matter.
  After a notification there's a cooldown, so one opening doesn't turn into a text every few minutes.

| Endpoint | What it does |
|---|---|
| `GET /v2/locations/` | List enrollment centers |
| `GET /v2/locations/<id>` | Next available appointment at one center |
| `POST /v2/user/` | Sign up with a phone number, email and location IDs |
| `GET /v2/user/<id>` | Look up a user |

## Running it locally

You need Python 3.10 and a local MongoDB.

```sh
python3.10 -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env              # then fill in your Twilio details
FLASK_APP=app.main flask run      # the API, on port 5000
python clock.py                   # the scheduler, in a second terminal
```

Load the enrollment centers once with `GET /v2/locations/` before looking one up.

Texts are only sent when `ENABLE_SMS=True`. Otherwise they're just logged.

## Deployment

The `Procfile` runs the API and the clock as two Heroku processes. Set `HOST` to the API's URL so the clock
can reach it.

## License

[MIT](LICENSE)
