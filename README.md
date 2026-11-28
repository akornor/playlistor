## Playlistor
Simply transfer playlists between Apple Music and Spotify.

## Demo
![Demo](demo.gif)

## Installing
Use Python 3.14.10, [uv](https://docs.astral.sh/uv/), and Redis.
Create `.env` and set the appropriate environment variables. For example:
```
	REDIS_URL=redis://localhost:6379
	SPOTIFY_REDIRECT_URI=http://localhost:8000/callback
	SPOTIFY_CLIENT_ID=Loremipsumdolorsitamet
	SPOTIFY_CLIENT_SECRET=Loremipsumdolorsitamet
	APPLE_KEY_ID=Loremipsumdolorsitamet
	APPLE_TEAM_ID=Loremipsumdolorsitamet
	APPLE_PRIVATE_KEY=Loremipsumdolorsitamet
```
Create the environment and install the locked development dependencies:

```sh
uv python install 3.14.10
uv sync --locked
uv run --env-file .env --no-sync python manage.py migrate
```

Start Redis, then run the web server and worker in separate terminals:

```sh
uv run --env-file .env --no-sync python manage.py runserver
uv run --env-file .env --no-sync python manage.py runworker
```

For production, use `uv sync --locked --no-dev`. Dependencies are declared in
`pyproject.toml` and locked in `uv.lock`; there are no requirements files.

### Updating dependencies

Add dependencies with `uv add PACKAGE` (or `uv add --dev PACKAGE` for tools).
To update existing dependencies within the declared version constraints:

```sh
uv lock --upgrade
uv sync --locked
uv run --env-file .env --no-sync python manage.py test
```

Commit both `pyproject.toml` and `uv.lock`. The lockfile supports development
on macOS and deployment on Ubuntu without separate platform-specific files.

## Usage
Navigate to `localhost:8000`. You'll be required to login with your Spotify credentials on first attempt.

## TODO
- [X] Add feature to convert apple music playlist to spotify

## Thanks and Acknowledgments
Thanks to Maame, Mayor, Samuel, Elikem, Diayan, Ike, Paul and Christian for helping me put this together. Not sure we'll have playlistor without you guys.
